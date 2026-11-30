"""Compare same-rail capacitor paths on the filled native board. 0.035 mm octilinear copper mesh."""
from engine import *
import hashlib
source=Path(sys.argv[1]);out=Path(sys.argv[2]);d=Board(source,.035)
parts={'U4':['C1','C3','C5','C7','C12'],'U5':['C4','C6','C14','C2','C13'],'U11':['C1','C3','C5','C7','C12']}
rows=[];sha=hashlib.sha256(source.read_bytes()).hexdigest()
def walk(src,targets):
 pred,dist,m,v=d.search(src,new=False)
 for dest,typ in targets:
  z=d.key(d.pads[dest].GetPosition());path=[]
  while z>=0:path.append(z);z=int(pred[z])
  path.reverse()
  if len(path)==1:raise ValueError(f'Unsampled {src} to {dest}')
  r=d.metric(path,m,v);trans=[];prior=None
  for a,b in zip(path,path[1:]):
   xx,yy,li=d.xy(a);x,y,lk=d.xy(b)
   if li!=lk and (x,y)!=prior:trans.append((x,y))
   prior=(x,y) if li!=lk else None
  rows.append([sha,src,dest,typ,r['planar_mm'],r['vertical_mm'],r['total_mm'],len(trans)])
for u,refs in parts.items():
 for pin in ('5','2'):
  src=u+'.'+pin;net=d.pads[src].GetNetname()
  targets=[(next(k for k,q in d.pads.items() if k.startswith(ref+'.') and q.GetNetname()==net),'bulk' if ref in ('C13','C2') else '100nF') for ref in refs]
  walk(src,targets)
walk('J6.5',[(dest,'3V3 feed') for dest in ('C14.2','U5.5','C13.1','C2.1')])
with out.open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['board_sha256','source','sink','role','planar_mm','vertical_mm','path_mm','plated_locations']);w.writerows(rows)
