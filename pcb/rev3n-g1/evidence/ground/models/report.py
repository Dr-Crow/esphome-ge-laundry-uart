"""Render before/after native ground mesh loss and voltage. Each field is normalized to one ampere."""
from pathlib import Path
import argparse,csv,numpy as np
p=argparse.ArgumentParser();p.add_argument('before');p.add_argument('after');p.add_argument('output',type=Path);p.add_argument('--name',default='Ground revision');a=p.parse_args()
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
d=Image.new('RGB',(1440,915),'#f9fafb');draw=ImageDraw.Draw(d)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(pos,s,size=18,color='#243747',heavy=False):
 draw.text(pos,s,font=ImageFont.truetype(bold if heavy else font,size),fill=color)
def palette(arr,cols,ticks):
 col=np.array(cols);rgb=np.stack([np.interp(arr,ticks,col[:,i]) for i in range(3)],axis=-1);return np.uint8(rgb)
fields=[np.load(a.before),np.load(a.after)];names=['Frozen Rev 3N',a.name];locs=[(36,143),(736,143)]
label((36,24),'GROUND RETURN  /  J1 pin 8 to J6 pin 6',33,heavy=True)
label((36,75),'Native four-layer copper pours, traces and plated holes. Matched 0.125 mm DC mesh at 15.2 µm inner copper.',21)
for i,m in enumerate(fields):
 z=m['voltage'];pwr=np.nansum(m['power'],axis=0)*1000;res=np.nansum(pwr);mask=np.isfinite(z).any(axis=0)
 # Give a continuous legend in mΩ per 0.5 × 0.5 mm spatial tile, independent of screen resolution.
 nx,ny=pwr.shape;pad=((0,-nx%4),(0,-ny%4));pp=np.pad(pwr,pad);pbin=pp.reshape(pp.shape[0]//4,4,pp.shape[1]//4,4).sum(axis=(1,3))
 pmask=np.pad(mask,pad).reshape(pp.shape[0]//4,4,pp.shape[1]//4,4).any(axis=(1,3))
 colors=[[233,240,237],[54,143,132],[249,190,78],[185,55,41],[76,23,44]];ticks=[0,.015,.1,.35,.9]
 rgb=palette(pbin,colors,ticks);rgb[~pmask]=[233,235,238]
 x,y=locs[i];label((x,y),names[i],25,heavy=True);label((x,y+38),f'{res:.2f} mΩ   ·   {res*.6:.2f} mV at 0.60 A',23,color='#20526b')
 img=Image.fromarray(rgb.transpose(1,0,2)).resize((662,303),Image.Resampling.NEAREST);d.paste(img,(x,y+80))
 label((x,y+390),'x = 0 mm',15);label((x+546,y+390),'59.944 mm',15)
 # Color scale of resistive potential on In1.
 g=z[1]*.6*1000;rgb=palette(np.nan_to_num(g),[[43,54,99],[45,123,151],[81,178,126],[222,207,90],[203,89,75]],[0,4,8,13,21]);rgb[~np.isfinite(g)]=[233,235,238]
 d.paste(Image.fromarray(rgb.transpose(1,0,2)).resize((662,303),Image.Resampling.NEAREST),(x,599))
for q,(description,colors,ticks) in enumerate([('Local dissipation in mΩ per 0.5 mm square under a 1 A load',[[233,240,237],[54,143,132],[249,190,78],[185,55,41],[76,23,44]],[0,.015,.1,.35,.9])]):
 label((36,116),description,17,color='#536674')
label((36,552),'Inner layer 1 potential, relative to J1 ground at 0.60 A',20,heavy=True)
for j,(v,c) in enumerate(zip([0,.015,.1,.35,.9],['#e9f0ed','#368f84','#f9be4e','#b93729','#4c172c'])):
 xx=810+105*j;draw.rectangle((xx,123,xx+17,139),fill=c);label((xx+23,119),str(v)+'+',13)
for j,(v,c) in enumerate(zip([0,4,8,13,21],['#2b3663','#2d7b97','#51b27e','#decf5a','#cb594b'])):
 xx=810+105*j;draw.rectangle((xx,562,xx+17,578),fill=c);label((xx+23,558),str(v)+' mV',14)
a.output.parent.mkdir(exist_ok=True,parents=True);d.save(a.output)
