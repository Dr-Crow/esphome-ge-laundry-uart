"""Resolve tapered /D11_K copper with its actual polygon boundaries and fixed-potential terminal lands."""
import csv,math,sys
from pathlib import Path
import pcbnew as k
import numpy as np
from PIL import Image,ImageDraw
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
board=k.LoadBoard(sys.argv[1]);dstfile=Path(sys.argv[2]);layers=[k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu]
pads={fp.GetReference()+'.'+pad.GetNumber():pad for fp in board.GetFootprints() for pad in fp.Pads() if pad.GetNetname()=='/D11_K'}
items=[t for t in board.GetTracks() if t.GetNetname()=='/D11_K'];vias=[t for t in items if isinstance(t,k.PCB_VIA)];tracks=[t for t in items if not isinstance(t,k.PCB_VIA)]
assert len(vias)<=1 and all(not isinstance(t,k.PCB_ARC) for t in tracks)
def shape(t,layer):
    ps=k.SHAPE_POLY_SET();t.TransformShapeToPolygon(ps,layer,0,1000,k.ERROR_INSIDE)
    polys=[]
    for i in range(ps.OutlineCount()):
        o=ps.COutline(i);polys.append([(o.CPoint(j).x/1e6,o.CPoint(j).y/1e6) for j in range(o.PointCount())])
    return polys
def solve(ly,copper,src,dst,grid):
    a=shape(src,ly);c=shape(dst,ly);base=[*a,*c,*[p for t in copper for p in shape(t,ly)]];xs,ys=zip(*[pt for poly in base for pt in poly])
    ox,oy=math.floor(min(xs)/grid)*grid-grid,math.floor(min(ys)/grid)*grid-grid
    size=(math.ceil((max(xs)-ox)/grid)+3,math.ceil((max(ys)-oy)/grid)+3)
    def bit(ps):
        im=Image.new('1',size,False);draw=ImageDraw.Draw(im)
        for poly in ps:draw.polygon([((x-ox)/grid,(y-oy)/grid) for x,y in poly],fill=True)
        return np.asarray(im)
    mask=bit(base);high=bit(a);low=bit(c)
    assert not (high&low).any()
    ix=np.full(mask.shape,-1,np.int32);ix[mask]=np.arange(mask.sum());l=[];r=[]
    for v,w in [(ix[:,:-1],ix[:,1:]),(ix[:-1,:],ix[1:,:])]:
        ok=(v>=0)&(w>=0);l.extend(v[ok]);r.extend(w[ok])
    l,r=np.asarray(l),np.asarray(r);ones=np.ones(l.size)
    mat=coo_matrix((np.r_[ones,ones,-ones,-ones],(np.r_[l,r,l,r],np.r_[l,r,r,l])),shape=(mask.sum(),mask.sum())).tocsr()
    volts=np.zeros(mask.sum());volts[ix[high]]=1.;free=ix[mask&~(high|low)];volts[free]=spsolve(mat[free][:,free],-(mat[free]@volts))
    current=(mat@volts)[ix[high]].sum();return 1/current
out=[]
for grid in [.025,.016,.0125]:
 bylayer={}
 for ly in layers:
    tr=[t for t in tracks if t.GetLayer()==ly]
    if not tr:continue
    a=pads['D11.1'] if ly==k.F_Cu else vias[0]
    c=vias[0] if vias and ly==k.F_Cu else pads['JP3.1']
    bylayer[ly]=solve(ly,tr,a,c,grid)
 assert len(bylayer)==len(vias)+1
 for inner in [15.2,30.48]:
    film=sum(nsq*17.24/(35 if ly in (k.F_Cu,k.B_Cu) else inner) for ly,nsq in bylayer.items())
    if vias:
        ll=next(ly for ly in bylayer if ly!=k.F_Cu);depth=[0,.22,1.32,1.6][layers.index(ll)]
        # Target electrode is the JP3 PTH land on the arrival layer. The soldered
        # jumper and post-terminal section of that barrel are outside the model.
        barrel=.01724*depth/(math.pi*(vias[0].GetDrillValue()/1e6)*.020)
    else:barrel=0.
    ohm=barrel+film;out.append(dict(mesh_mm=grid,inner_um=inner,front_squares=round(bylayer.get(k.F_Cu,0),5),In2_squares=round(bylayer.get(k.In2_Cu,0),5),film_mOhm=round(film,4),via_barrel_mOhm=round(barrel,4),total_mOhm=round(ohm,4),drop_0p60A_mV=round(ohm*.6,4),loss_1p01A_mW=round(ohm*1.01**2,4)))
with dstfile.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
print(out[-2:])
