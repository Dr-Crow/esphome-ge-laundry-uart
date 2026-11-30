import ctypes,os,sys,math,json,csv,collections
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
import pcbnew as p
from scipy.ndimage import maximum_filter
class Board:
 def __init__(self,path,step=.05):
  self.path=Path(path);self.b=b=p.LoadBoard(str(self.path.resolve()));self.layers=[p.F_Cu,p.In1_Cu,p.In2_Cu,p.B_Cu]
  self.step=step;self.g=round(step*1e6);bb=b.GetBoardEdgesBoundingBox();self.w=math.ceil(bb.GetRight()/self.g)+2;self.h=math.ceil(bb.GetBottom()/self.g)+2;self.plane=self.w*self.h
  self.items=[*b.GetPads(),*b.GetTracks()];self.pads={q.GetParentFootprint().GetReference()+'.'+q.GetNumber():q for q in b.GetPads()};self.maps={};self.cache={}
 def grid(self,v):return round(v.x/self.g),round(v.y/self.g)
 def key(self,v,li=0):
  x,y=self.grid(v);return int(li*self.plane+y*self.w+x)
 def xy(self,n):return n%self.w,(n%self.plane)//self.w,n//self.plane
 def points(self,c):return [self.grid(c.CPoint(i)) for i in range(c.PointCount())]
 def draw(self,im,poly):
  d=ImageDraw.Draw(im)
  for i in range(poly.OutlineCount()):
   pts=self.points(poly.Outline(i))
   if len(pts)>2:d.polygon(pts,1)
   for j in range(poly.HoleCount(i)):
    pts=self.points(poly.Hole(i,j))
    if len(pts)>2:d.polygon(pts,0)
 def shape(self,uid,t,l,gap):
  k=(uid,l,gap)
  if k not in self.cache:
   poly=p.SHAPE_POLY_SET();t.TransformShapeToPolygon(poly,l,round(gap*1e6),1500,p.ERROR_OUTSIDE if gap else p.ERROR_INSIDE)
   self.cache[k]=[self.points(poly.Outline(i)) for i in range(poly.OutlineCount())]
  return self.cache[k]
 def field(self,net,width=.23,dia=.55,guard=.018):
  if (net,width,dia,guard) in self.maps:return self.maps[net,width,dia,guard]
  dims=(self.w,self.h);black=lambda:Image.new('L',dims,0)
  metals=[black() for _ in range(4)];obs=[black() for _ in range(4)];obs_v=black();vd=ImageDraw.Draw(obs_v)
  ds=[ImageDraw.Draw(i) for i in obs];ms=[ImageDraw.Draw(i) for i in metals];via=np.zeros((self.h,self.w),np.uint8)
  for z in self.b.Zones():
   if not z.GetIsRuleArea():
    if z.GetNetname()==net:
     for li,l in enumerate(self.layers):
      if z.IsOnLayer(l):self.draw(metals[li],z.GetFilledPolysList(l))
    continue
   poly=z.Outline()
   for li,l in enumerate(self.layers):
    if not z.IsOnLayer(l):continue
    if z.GetDoNotAllowTracks():
     im=black();self.draw(im,poly);a=(maximum_filter(np.asarray(im),size=2*math.ceil((width/2+.05)/self.step)+1));obs[li].paste(Image.fromarray(a),mask=Image.fromarray(a*255))
    if z.GetDoNotAllowVias():
     im=black();self.draw(im,poly);a=maximum_filter(np.asarray(im),size=2*math.ceil((dia/2+.05)/self.step)+1);obs_v.paste(Image.fromarray(a),mask=Image.fromarray(a*255))
  netgap=.25 if net in ('+3V3','+5V') else .2
  for t in self.items:
   uid=t.m_Uuid.AsString();own=t.GetNetname()==net;isp=isinstance(t,p.PAD);isv=isinstance(t,p.PCB_VIA);cl=max(netgap,{'Power':.25,'Switching':.30}.get(t.GetNetClassName(),.2))
   for li,l in enumerate(self.layers):
    if not t.IsOnLayer(l):continue
    if own:
     for pts in self.shape(uid,t,l,0):
      if len(pts)>2:ms[li].polygon(pts,1)
     if not (isp or isv):continue
    elif not own:
     for pts in self.shape(uid,t,l,cl+width*.5+guard):
      if len(pts)>2:ds[li].polygon(pts,1)
    vg=(dia/2+.105+guard) if own and isp else (cl+dia*.5+guard)
    for pts in self.shape(uid,t,l,vg):
     if len(pts)>2:vd.polygon(pts,1)
   if own and (isv or (isp and t.HasDrilledHole())):x,y=self.grid(t.GetPosition());via[y,x]=1
  mat=np.array([np.asarray(x) for x in metals]);clear=np.array([np.asarray(x)==0 for x in obs],np.uint8);valid=np.array(np.asarray(obs_v)==0,np.uint8)
  for mask,di in [(valid,dia),(clear,width)]:
   n=math.ceil((.33+di/2+guard)/self.step);mask[..., :n,:]=0;mask[..., -n:,:]=0;mask[..., :, :n]=0;mask[..., :, -n:]=0
  self.maps[net,width,dia,guard]=mat,clear,via,valid;return mat,clear,via,valid
 def search(self,pin,material=1.7,viafee=3.6,width=.23,dia=.55,new=True):
  q=self.pads[pin];m,c,v,sv=self.field(q.GetNetname(),width,dia);s=self.key(q.GetPosition());pr=np.empty(m.shape,np.int32);d=np.empty(m.shape,np.float32)
  lib(self.w,self.h,self.step,m,c if new else np.zeros_like(c),v,sv if new else np.zeros_like(sv),s,material,viafee,pr,d)
  return pr.ravel(),d.ravel(),m,v
 def route(self,src,dst,material=1.7,viafee=3.6,width=.23,dia=.55,new=True):
  pr,d,m,v=self.search(src,material,viafee,width,dia,new);n=self.key(self.pads[dst].GetPosition());path=[]
  if d[n]>1e20:return [],None,None
  while n>=0:path.append(n);n=int(pr[n])
  path.reverse();return path,m,v
 def metric(self,path,m,v):
  h=0;z=0;new=0;barrel=0;newv=0
  for n,b in zip(path,path[1:]):
   x,y,l=self.xy(n);xx,yy,k=self.xy(b)
   if l==k:
    val=math.hypot(xx-x,yy-y)*self.step;h+=val
    if not(m[l,y,x] and m[k,yy,xx]):new+=val
   else:z+=abs([0,.22,1.32,1.6][l]-[0,.22,1.32,1.6][k]);barrel+=1;newv+=not v[y,x]
  return dict(planar_mm=round(h,3),vertical_mm=round(z,3),total_mm=round(h+z,3),transitions=barrel,new_mm=round(new,3),new_vias=int(newv))
lib=ctypes.CDLL(str(Path(__file__).resolve().parent/'path.so')).paths
u8=np.ctypeslib.ndpointer(dtype=np.uint8,flags='C_CONTIGUOUS');i32=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS');f32=np.ctypeslib.ndpointer(dtype=np.float32,flags='C_CONTIGUOUS')
lib.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_double,u8,u8,u8,u8,ctypes.c_int,ctypes.c_double,ctypes.c_double,i32,f32]
