"""Screen how much of each external power trace projects onto a neighboring filled ground plane."""
import csv,math,sys
from collections import defaultdict
from pathlib import Path
import pcbnew as k

board=k.LoadBoard(sys.argv[1])
out=Path(sys.argv[2])
layers={k.F_Cu:k.In1_Cu,k.B_Cu:k.In2_Cu}
z={l:[zone.GetFilledPolysList(l) for zone in board.Zones()
      if not zone.GetIsRuleArea() and zone.GetNetname()=='GND' and zone.IsOnLayer(l) and zone.IsFilled()] for l in layers.values()}
nets={'VDC','/ALT_PWR','/V_INPUT','/BUCK_SW','/BUCK_5V','/D11_K','+5V','+3V3'}
groups=defaultdict(lambda:[0.,0.,0.])
for t in board.GetTracks():
    net=t.GetNetname();layer=t.GetLayer()
    if not isinstance(t,k.PCB_TRACK) or isinstance(t,k.PCB_VIA) or net not in nets or layer not in layers:continue
    if isinstance(t,k.PCB_ARC):raise ValueError('Arc screen unsupported')
    a,b=t.GetStart(),t.GetEnd()
    length=math.hypot(b.x-a.x,b.y-a.y)/1e6
    if length==0:continue
    count=math.ceil(length/.10);pitch=length/count;run=0
    data=groups[net,layer];data[0]+=length
    for i in range(count):
        f=(i+.5)/count
        pt=k.VECTOR2I(round(a.x+(b.x-a.x)*f),round(a.y+(b.y-a.y)*f))
        if any(poly.Collide(pt) for poly in z[layers[layer]]):run=0
        else:
            data[1]+=pitch;run+=pitch;data[2]=max(data[2],run)
with out.open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['net','trace_layer','nearest_inner_layer','external_trace_mm','projected_filled_GND_percent','longest_single_segment_gap_mm','filled_plane_available'])
    for (net,layer),(total,miss,gap) in sorted(groups.items()):
        avail=bool(z[layers[layer]])
        w.writerow([net,board.GetLayerName(layer),board.GetLayerName(layers[layer]),round(total,3),round(100*(1-miss/total),2) if avail else '',round(gap,3) if avail else '',avail])
