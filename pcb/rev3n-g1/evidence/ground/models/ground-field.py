"""Four-layer resistive mesh of the actual GND fills, with plated GND vias and connector pins.
Run using /usr/bin/python3 with KiCad 9 pcbnew, NumPy and SciPy. Input is a board filename.
Mesh width is in mm. Contact snapping and the treatment of thermal spokes are approximations."""
import sys,csv
from pathlib import Path
import pcbnew as k,numpy as np
from scipy.sparse import coo_matrix,csgraph
from scipy.sparse.linalg import factorized
import json,hashlib
b=k.LoadBoard(sys.argv[1]);step=float(sys.argv[2]);ofile=sys.argv[3];bb=b.GetBoardEdgesBoundingBox();assert bb.GetLeft()/1e6>-.5 and bb.GetTop()/1e6>-.5, "Board must use nonnegative outline coordinates";nx=int(np.ceil(bb.GetRight()/1e6/step));ny=int(np.ceil(bb.GetBottom()/1e6/step))
zones={z.GetLayer():z for z in b.Zones() if z.GetNetname()=='GND'}
layers=[k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu];edges=[];nn=0;indexes=[]
def vec(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
import collections,math
metal=collections.defaultdict(list)
def register(obj,layers):
 bb=obj.GetBoundingBox();a,c=bb.GetOrigin(),bb.GetEnd()
 for layer in layers:
  for i in range(math.floor(a.x/3e6),math.floor(c.x/3e6)+1):
   for j in range(math.floor(a.y/3e6),math.floor(c.y/3e6)+1):metal[layer,i,j].append(obj)
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname()=='GND':register(p,[ly for ly in layers if p.IsOnLayer(ly)])
for t in b.GetTracks():
 if t.GetNetname()=='GND':register(t,layers if t.GetClass()=='PCB_VIA' else [t.GetLayer()])
def filled(x,y):
 pt=vec(x,y);return polys.Collide(pt) or any(o.HitTest(pt) for o in metal.get((layer,math.floor(x/3),math.floor(y/3)),[]))
missing=[b.GetLayerName(l) for l in layers if l not in zones or not zones[l].IsFilled()]
if missing:
 Path(ofile).write_text('source,sink,mesh_mm,inner_um,status,path_mOhm\n'+'J1.8,J6.6,'+str(step)+',15.2,missing_filled_'+('_'.join(missing))+',\n')
 sys.exit(0)
for layer,num in zip(layers,range(4)):
 polys=zones[layer].GetFilledPolysList(layer)
 grid=np.full((nx,ny),-1,dtype=int)
 for i in range(nx):
  for j in range(ny):
   x=(i+.5)*step;y=(j+.5)*step
   if not filled(x,y):continue
   grid[i,j]=nn
   if i>0 and grid[i-1,j]>=0 and filled(x-step/2,y):edges.append((grid[i-1,j],nn,num,0))
   if j>0 and grid[i,j-1]>=0 and filled(x,y-step/2):edges.append((grid[i,j-1],nn,num,0))
   nn+=1
 indexes.append(grid)
contacts=[]
for t in b.GetTracks():
 if t.GetClass()=='PCB_VIA' and t.GetNetname()=='GND':
  p=t.GetStart();contacts.append((None,p.x/1e6,p.y/1e6,t.GetDrillValue()/1e6))
for f in b.GetFootprints():
 for pad in f.Pads():
  if pad.GetNetname()=='GND' and pad.GetDrillSize().x>0:
   p=pad.GetPosition();contacts.append((f.GetReference()+'.'+pad.GetNumber(),p.x/1e6,p.y/1e6,pad.GetDrillSize().x/1e6))
pins={}
for name,x,y,diam in contacts:
 last=None
 for l,g in enumerate(indexes):
  i,j=int(x/step),int(y/step);span=int(.85/step)+1
  opts=[(((ii+.5)*step-x)**2+((jj+.5)*step-y)**2,g[ii,jj]) for ii in range(max(0,i-span),min(i+span+1,nx)) for jj in range(max(0,j-span),min(j+span+1,ny)) if g[ii,jj]>=0]
  if not opts:continue
  ds,node=min(opts)
  if ds>.85**2:continue
  if last:
   z=[0,.22,1.32,1.6];R=.00001724*(z[l]-z[last[0]])/(np.pi*diam*.020)
   edges.append((last[1],node,4,R))
  if name and l==0:pins[name]=node
  last=(l,node)
# SMD terminals are attached only to a sampled copper point inside their own pad.
for f in b.GetFootprints():
 for pad in f.Pads():
  name=f.GetReference()+'.'+pad.GetNumber()
  if pad.GetNetname()!='GND' or name in pins:continue
  l=0 if pad.IsOnLayer(k.F_Cu) else 3;g=indexes[l];p=pad.GetPosition()
  x,y=p.x/1e6,p.y/1e6;i,j=int(x/step),int(y/step);q=[]
  for ii in range(max(0,i-4),min(nx,i+5)):
   for jj in range(max(0,j-4),min(ny,j+5)):
    xx,yy=(ii+.5)*step,(jj+.5)*step
    if g[ii,jj]>=0 and pad.HitTest(vec(xx,yy)):q.append(((xx-x)**2+(yy-y)**2,g[ii,jj]))
  if q:pins[name]=min(q)[1]
a,c,ly,r=np.array(edges).T;a=a.astype(int);c=c.astype(int);rows=[]
for inner in [15.2]:
 gs=np.divide(1,r,out=np.ones_like(r),where=r>0);gs[ly==0]=gs[ly==3]=35/.01724;gs[ly==1]=gs[ly==2]=inner/.01724
 rr=np.r_[a,c,a,c];cc=np.r_[a,c,c,a]
 M=coo_matrix((np.r_[gs,gs,-gs,-gs],(rr,cc)),shape=(nn,nn)).tocsr()
 _,labels=csgraph.connected_components(M);ref=pins.get('J1.8')
 if inner==30.48 and len(sys.argv)>4:
  grids=np.array([np.where(grid>=0,labels[np.maximum(grid,0)],-1) for grid in indexes])
  np.savez_compressed(sys.argv[4],grids=grids,step=step,pin_names=np.array(list(pins)),pin_groups=np.array([labels[pins[key]] for key in pins]))
 if ref is None:raise RuntimeError('No connector-ground mesh terminal')
 active=np.where((labels==labels[ref])&(np.arange(nn)!=ref))[0];index={n:i for i,n in enumerate(active)}
 solve=factorized(M[active][:,active].tocsc())
 pairs=[('J1.8','J6.6'),('J1.8','U8.4'),('J1.8','C9.2'),('J1.8','J7.1'),('J6.6','U5.2'),('U9.8','C31.2'),('U10.8','C32.2'),('U8.4','C9.2'),('U8.4','C16.2'),('U8.4','C17.2')]
 pairs.extend([('U9.8','C20.2'),('U10.8','C21.2'),('U8.4','C10.1'),('U8.4','C30.2'),('J6.6','U11.2'),('J6.6','U4.2')])
 for src,dst in pairs:
  a1=pins.get(src);a2=pins.get(dst)
  if not all(n==ref or n in index for n in [a1,a2]):res=None
  else:
   rhs=np.zeros(len(active))
   if a1!=ref:rhs[index[a1]]-=1
   if a2!=ref:rhs[index[a2]]+=1
   v=solve(rhs);res=float(rhs@v)*1000
   if src=='J1.8' and dst=='J6.6':
    u=np.full(nn,np.nan);u[ref]=0;u[active]=v
    energy=gs*(u[a]-u[c])**2
    node_energy=np.zeros(nn)
    np.add.at(node_energy,a,energy*.5);np.add.at(node_energy,c,energy*.5)
    def project(s):return np.array([np.where(gi>=0,s[np.maximum(gi,0)],np.nan) for gi in indexes])
    np.savez_compressed(ofile+'.field.npz',step=step,voltage=project(u),power=project(node_energy),edge_layer_mW=[np.nansum(energy[ly==x])*1000 for x in range(5)])

  rows.append([src,dst,step,inner,'sampled' if res is not None else 'unsampled_or_open',res,None if res is None else res*.60,None if res is None else res*1.01,None if res is None else res*.6**2,None if res is None else res*1.01**2,len(active),len(contacts)])
with open(ofile,'w') as f:
 w=csv.writer(f);w.writerow(['source','sink','mesh_mm','inner_um','status','path_mOhm','drop_at_0p6A_mV','drop_at_1p01A_mV','loss_at_0p6A_mW','loss_at_1p01A_mW','connected_mesh_nodes','ground_contacts']);w.writerows(rows)
