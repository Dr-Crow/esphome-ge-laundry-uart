"""Build a removable clear print runner on the three indexing keys, in mm.
Run with cadquery-ocp, the enclosure archive's source/interior on PYTHONPATH,
and GE_CASE_INPUTS set as specified in that archive.
"""
from pathlib import Path
import sys,json
from interior import solid
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
from OCP.BRepExtrema import BRepExtrema_DistShapeShape

def pieces(s):
    it=TopExp_Explorer(s,TopAbs_SOLID)
    while it.More():
        yield it.Current();it.Next()
if __name__=='__main__':
    source=Path(sys.argv[1]);out=Path(sys.argv[2])
    guides=[solid.read(source/(k+'.step')) for k in ('D4-WIFI','D5-AUX','D6-BUS')]
    # Every key ends in a flat face at maximum X, with the same keyed local profile.
    ends=[solid.bounds(solid.common(g,solid.box(0,0,28.4,70,12,.1)))[3] for g in guides]
    tree=solid.box(ends[0]+.8,10.,28.1,ends[-1]-ends[0]+1.3,1.4,1.2)
    for x in ends:
        tree=solid.fuse(tree,solid.box(x+1.05,6.12,28.12,.98,4.50,1.03))
        tree=solid.fuse(tree,solid.box(x-.18,6.17,28.24,1.55,.66,.66))
    for g in guides:tree=solid.fuse(tree,g)
    solid.write(tree,out/'guide-carrier')
    tree=solid.read(out/'guide-carrier.step');assert len(list(pieces(tree)))==1
    recovered=[]
    for x in ends:
        # Ideal flush cut on the outer face of the indexing tab; avoids the optical rod.
        tree=solid.cut(tree,solid.box(x,6.,28.15,.8,1.05,.9))
    for g in guides:
        candidates=list(pieces(tree))
        match=max(candidates,key=lambda p:solid.volume(solid.common(p,g)))
        delta=abs(solid.volume(match)-solid.volume(g))
        missing=solid.volume(solid.cut(g,match));added=solid.volume(solid.cut(match,g))
        assert delta<1e-4 and missing<1e-4 and added<1e-4,(delta,missing,added)
        recovered.append({'original_mm3':round(solid.volume(g),4),'lost_mm3':round(missing,6),'excess_mm3':round(added,6)})
    assert len(list(pieces(tree)))==4
    (out/'guide-trim-check.json').write_text(json.dumps(recovered,indent=2)+'\n')
