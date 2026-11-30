"""Measure physical series centerlines and nearest dedicated GND vias, without plane assumptions."""
import csv,json,math,sys
from pathlib import Path
from shapely.geometry import Point,Polygon
import networkx as nx
root=Path(sys.argv[1]);D=json.loads((root/'rail-geometry.json').read_text()); rows=[]
def trace_graph(net):
 d=D[net];g=nx.Graph()
 for a,b,w,l in d['tracks']:
  a,b=tuple(a),tuple(b);g.add_edge((a,l),(b,l),length=math.dist(a,b),width=w)
 for co,diam,drill in d['vias']:
  p=tuple(co)
  # Only actual same-coordinate track anchors allow interlayer transitions.
  contact=[(p,l) for l in range(4) if (p,l) in g]
  for x in contact:
   for y in contact:
    if x!=y:g.add_edge(x,y,length=0,width=0,barrel=p)
 return g,{p:(ls,Polygon(v).buffer(0)) for p,ls,v in d['pads']}
def anchors(g,pad):
 layers,poly=pad;return [n for n in g if n[1] in layers and poly.distance(Point(n[0]))<1e-6]
def route(g,src,dst):
 choices=[]
 for a in src:
  dd,pp=nx.single_source_dijkstra(g,a,weight='length')
  for b in dst:
   if b in dd:choices.append((dd[b],pp[b]))
 return min(choices,key=lambda t:t[0]) if choices else (None,[])
def via_route(g,pads,name):
 dst={(tuple(co),0) for co,diam,drill in D['GND']['vias']};center=pads[name][1].centroid;choices=[]
 for a in anchors(g,pads[name]):
  length,path=route(g,[a],dst)
  if path:choices.append((length+center.distance(Point(a[0])),path[-1][0],length))
 if not choices:return None,None,None
 total,via,length=min(choices)
 return round(total,4),via,round(length,4)
g,pads=trace_graph('/V_INPUT');gg,gpads=trace_graph('GND')
for unit,cap in [('U9','C31'),('U10','C32')]:
 src,dst=pads[unit+'.6'],pads[cap+'.1'];sinks=anchors(g,dst);sinks=sorted(sinks,key=lambda v:dst[1].centroid.distance(Point(v[0])));length,path=(None,[])
 for end in sinks:
  length,path=route(g,anchors(g,src),[end])
  if path:break
 edges=[g.get_edge_data(a,b) for a,b in zip(path,path[1:])]
 cr,cv,_=via_route(gg,gpads,cap+'.2');ur,uv,_=via_route(gg,gpads,unit+'.8')
 rows.append(dict(source=unit+'.6',sink=cap+'.1',series_track_mm=None if length is None else round(length,4),status='connected' if path else 'no_explicit_track_path',
  centerline_layers=','.join(str(n) for n in sorted({v[1] for v in path})),via_positions=' '.join(str(e['barrel']) for e in edges if 'barrel' in e),
  min_width_mm=min([e['width'] for e in edges if e['width']>0],default=None),land_edge_to_edge_mm=round(src[1].distance(dst[1]),4),
  cap_GND_center_to_via_via_track_mm=cr,efuse_GND_center_to_via_via_track_mm=ur,cap_GND_via=cv,efuse_GND_via=uv,return_via_separation_lower_bound_mm=round(math.dist(cv,uv),4) if cv and uv else None))
with (root/'bypass.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)

# Additional high di/dt or analog-control pairs. Report the shortest explicitly
# anchored centerline between existing lands; exclude in-pad endpoint offsets.
pairs=[('VDC','U9.5','C20.1'),('/ALT_PWR','U10.5','C21.1'),
 ('VDC','D18.1','U9.5'),('/ALT_PWR','D20.1','U10.5'),
 ('/V_INPUT','U8.3','C9.1'),('/V_INPUT','U8.3','C10.2'),
 ('/BUCK_SW','U8.5','L1.1'),('/BUCK_SW','U8.5','C15.2'),
 ('/BUCK_BST','U8.6','C15.1'),('/BUCK_5V','L1.2','C16.1'),
 ('/BUCK_5V','L1.2','C17.1'),('/PIN1_ILM','U9.9','R34.1'),
 ('/PIN3_ILM','U10.9','R41.1')]
with (root/'sensitive-routes.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['net','source','sink','status','nearest_land_gap_mm','shortest_explicit_centerline_mm','via_transitions','layer_numbers','min_track_width_mm'])
 for net,src,dst in pairs:
  graph,ps=trace_graph(net);p1,p2=ps[src],ps[dst]
  length,nodes=route(graph,anchors(graph,p1),anchors(graph,p2))
  es=[graph.get_edge_data(a,b) for a,b in zip(nodes,nodes[1:])]
  w.writerow([net,src,dst,'explicit' if nodes else 'no_single_anchored_chain',round(p1[1].distance(p2[1]),3),
   round(length,3) if length is not None else '',sum('barrel' in edge for edge in es) if nodes else '',
   '/'.join(str(l) for l in sorted({node[1] for node in nodes})),min([edge['width'] for edge in es if edge['width']],default='')])
