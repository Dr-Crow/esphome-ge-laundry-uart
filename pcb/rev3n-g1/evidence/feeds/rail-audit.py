"""DC conductance paths and actual routed geometry. JSON exported by KiCad."""
import csv,json,math,sys
from collections import Counter,defaultdict
from pathlib import Path
import networkx as nx,numpy as np
from scipy.sparse.linalg import spsolve
from shapely.geometry import LineString,Point,Polygon
from shapely.ops import nearest_points

root=Path(sys.argv[1]);data=json.loads((root/'rail-geometry.json').read_text())
LAYERS=['F.Cu','In1.Cu','In2.Cu','B.Cu']
pairs={'VDC':[('J1.1','U9.5')], '/ALT_PWR':[('J1.3','U10.5')], '/V_INPUT':[('U9.6','U8.3'),('U10.6','U8.3'),('U9.6','C31.1'),('U10.6','C32.1'),('C9.1','U8.3'),('C10.2','U8.3')], '/BUCK_SW':[('U8.5','L1.1')], '/BUCK_5V':[('L1.2','D11.2'),('L1.2','C16.1'),('L1.2','C17.1')], '/D11_K':[('D11.1','JP3.1')], '+5V':[('JP3.2','J6.7'),('JP3.2','U4.5')], '+3V3':[('J6.5','U5.5'),('J6.5','C14.2'),('J6.5','C13.1')]}
pairs['VDC'].append(('C20.1','U9.5'))
pairs['/ALT_PWR'].append(('C21.1','U10.5'))
pairs['/V_INPUT'].extend([('C30.1','U8.3'),('U9.6','C9.1'),('U10.6','C9.1')])
pairs['+5V'].extend([('JP3.2','U11.5'),('J6.7','U11.5'),('J6.7','U4.5')])
def write(name,rows):
 if rows:
  with (root/name).open('w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def model(n,gd):
 ts=[(LineString([a,c]),w,l) for a,c,w,l in gd['tracks']];pos=[{0.,round(line.length,6)} for line,w,l in ts];edges=[];contacts=[];pads=[(p,ls,Polygon(verts).buffer(0)) for p,ls,verts in gd['pads']]
 def node(i,s):
  s=round(float(s),6);pos[i].add(s);return (i,s)
 def between(i,j,p,q):
  contacts.append((node(i,ts[i][0].project(p)),node(j,ts[j][0].project(q))))
 for i,(a,w,l) in enumerate(ts):
  for j,(c,v,h) in enumerate(ts[:i]):
   if h!=l or a.distance(c)>(w+v)/2+.0001:continue
   pa,pc=nearest_points(a,c);between(i,j,pa,pc)
   for co in a.coords:
    p=Point(co)
    if c.distance(p)<=(w+v)/2+.0001:between(i,j,p,p)
   for co in c.coords:
    p=Point(co)
    if a.distance(p)<=(w+v)/2+.0001:between(i,j,p,p)
 for p,ls,poly in pads:
  for i,(a,w,l) in enumerate(ts):
   if l not in ls or a.distance(poly)>w/2+.0001:continue
   q,_=nearest_points(a,poly);contacts.append((p,node(i,a.project(q))))
   for co in a.coords:
    q=Point(co)
    if poly.distance(q)<=w/2+.0001:contacts.append((p,node(i,a.project(q))))
 for idx,(co,diam,drill) in enumerate(gd['vias']):
  p=Point(co);prev=None
  for layer,z in enumerate([0,.22,1.32,1.6]):
   v=('via'+str(idx),layer)
   if prev:edges.append((prev[0],v,.00001724*(z-prev[1])/(math.pi*drill*.020),None,idx))
   for i,(a,w,l) in enumerate(ts):
    if l==layer and a.distance(p)<=(diam+w)/2+.0001:contacts.append((v,node(i,a.project(p))))
   for name,ls,poly in pads:
    if layer in ls and poly.distance(p)<diam/2:contacts.append((name,v))
   prev=(v,z)
 for i,(line,w,l) in enumerate(ts):
  pts=sorted(pos[i]);edges.extend(((i,a),(i,c),.01724*(c-a)/w,l,i) for a,c in zip(pts,pts[1:]))
 uf=nx.utils.UnionFind()
 for a,c in contacts:uf.union(a,c)
 for inner in (15.2,30.48):
  G=nx.Graph();numeric=[]
  for a,c,r,l,ident in edges:
   a,c=uf[a],uf[c]
   if a==c:continue
   ohm=r if l is None else r/(35 if l in (0,3) else inner)
   if ohm<=0:continue
   G.add_edge(a,c,w=G.get_edge_data(a,c,{}).get('w',0)+1/ohm);numeric.append((a,c,ohm,l,ident))
  for a,c in pairs.get(n,()):
   A,C=uf[a],uf[c];res=None;currents=[];vias=set();loaded=[[] for _ in LAYERS]
   if A==C:res=0.
   elif A in G and C in G and nx.has_path(G,A,C):
    nodes=list(nx.node_connected_component(G,A));nodes.remove(A);nodes=[A]+nodes;lap=nx.laplacian_matrix(G.subgraph(nodes),nodelist=nodes,weight='w').tocsr()[1:,1:]
    ix=nodes.index(C)-1;rhs=np.zeros(len(nodes)-1);rhs[ix]=1.;sol=spsolve(lap,rhs)
    res=float(sol[ix])*1000;v=dict(zip(nodes,[0.,*sol]))
    for s,t,r,l,ident in numeric:
     if s not in v or t not in v:continue
     cur=abs(v[s]-v[t])/r
     if cur<.10:continue
     if l is None:vias.add(ident)
     else:loaded[l].append(ts[ident][1])
   yield dict(net=n,source=a,sink=c,inner_um=inner,status='connected' if res is not None else 'open',path_mOhm=None if res is None else round(res,3),
    drop_at_0p6A_mV=None if res is None else round(res*.6,3),drop_at_1p01A_mV=None if res is None else round(res*1.01,3),
    loss_at_0p6A_mW=None if res is None else round(res*.6**2,3),loss_at_1p01A_mW=None if res is None else round(res*1.01**2,3),
    loaded_vias_ge_10pct=len(vias),**{'min_loaded_'+LAYERS[i]+'_mm':min(ws) if ws else '' for i,ws in enumerate(loaded)})
widths=[];results=[]
for net,gd in data.items():
 bins=defaultdict(list)
 for a,b,w,l in gd['tracks']:bins[(l,w)].append(math.dist(a,b))
 for (l,w),lengths in sorted(bins.items()):
  widths.append(dict(net=net,layer=LAYERS[l],width_mm=w,segment_count=len(lengths),total_centerline_mm=round(sum(lengths),4),longest_segment_mm=round(max(lengths),4)))
 if net in pairs:results.extend(model(net,gd))
write('rails.csv',results);write('widths.csv',widths)
