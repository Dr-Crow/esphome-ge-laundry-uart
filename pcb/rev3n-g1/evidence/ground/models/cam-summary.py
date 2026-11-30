"""Read the actual Gerber aperture and plated-drill tool used at the fixed TP6 location."""
from pathlib import Path
import argparse,csv,re
pa=argparse.ArgumentParser();pa.add_argument('before',type=Path);pa.add_argument('after',type=Path);pa.add_argument('output',type=Path);args=pa.parse_args()
rows=[]
for variant,d in [('original',args.before),('revised',args.after)]:
 for layer in ['F_Cu','In1_Cu','In2_Cu','B_Cu','F_Mask','B_Mask']:
  text=next(d.glob('*-'+layer+'.gbr')).read_text().splitlines();aps={};active=None;found=[]
  for line in text:
   if a:=re.match(r'%ADD(\d+)C,([^*]+)\*%',line):aps[a[1]]=float(a[2])
   if a:=re.fullmatch(r'D(\d+)\*',line):active=a[1]
   if line=='X42650000Y-25650000D03*':found.append(aps[active])
  assert len(found)==1,(layer,found)
  rows.append((variant,layer,'Gerber circle (D03)',found[0]))
 dr=next(d.glob('*-PTH.drl')).read_text().splitlines();tools={};active=None;holes=[]
 for line in dr:
  if a:=re.fullmatch(r'T(\d+)C([0-9.]+)',line):tools[a[1]]=float(a[2])
  if a:=re.fullmatch(r'T(\d+)',line):active=a[1]
  if line=='X42.65Y-25.65':holes.append(tools[active])
 assert holes==[1.0],holes;rows.append((variant,'PTH drill','Excellon plated hit',holes[0]))
with args.output.open('w') as f:
 wr=csv.writer(f);wr.writerow(['board','layer','object_at_TP6_42.65_25.65_mm','diameter_mm']);wr.writerows(rows)
