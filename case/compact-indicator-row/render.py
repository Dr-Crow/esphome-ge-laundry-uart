"""Rasterize the shipped STL geometry with illustrative finishes; requires numpy and Pillow."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
PARENTS = {"3K":"rev3k", "3L":"rev3l-placement", "3M":"rev3m"}


def triangles(path):
    data = path.read_bytes()
    dt = np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])
    return np.frombuffer(data, dtype=dt, offset=84)['v'].astype(float)


def render(rev, chip):
    folder = ROOT / rev
    parent = ROOT.parents[1] / 'pcb' / PARENTS[rev] / 'case'
    parts = [(parent/'common-base.stl',(49,54,59)),(folder/f'lid-{chip}.stl',(228,233,233))]
    parts += list(zip(sorted(folder.glob('D*.stl')), [(63,182,104),(214,74,67),(239,182,56)]))
    geo, colours = [], []
    for path, rgb in parts:
        mesh = triangles(path)
        geo.extend(mesh)
        shading = np.tile(rgb,(len(mesh),1))
        if path.stem.startswith('lid'):
            z = mesh[:,:,2]
            ink = np.all(np.isclose(z,29.70,atol=.001),axis=1) | np.all(np.isclose(z,30.15,atol=.001),axis=1)
            shading[ink] = (54,60,63)
        colours.extend(shading)
    geo = np.asarray(geo)
    camera = np.array([-.17,-.68,1.36])
    camera /= np.linalg.norm(camera)
    right = np.cross([0,0,1],camera)
    right /= np.linalg.norm(right)
    up = np.cross(camera,right)
    proj = geo @ np.array([right,-up,camera]).T
    lo,hi = proj[:,:,:2].min((0,1)),proj[:,:,:2].max((0,1))
    w,h = 1600,970
    scale = min((w-100)/(hi[0]-lo[0]),(h-100)/(hi[1]-lo[1]))
    proj[:,:,:2] = (proj[:,:,:2]-(lo+hi)/2)*scale+[w/2,h/2]
    rgb = np.full((h,w,3),[236,241,240],dtype=np.uint8)
    depth = np.full((h,w),-np.inf)
    light = np.array([-.4,-.4,.82])
    for model,tri,colour in zip(geo,proj,colours):
        normal = np.cross(model[1]-model[0],model[2]-model[0])
        length = np.linalg.norm(normal)
        if length < 1e-10 or normal @ camera <= 0:
            continue
        colour = np.minimum(255,colour*(.60+.42*max(0,normal@light/length)))
        points = tri[:, :2]
        x0, y0 = np.floor(points.min(0)).astype(int)
        x1, y1 = np.ceil(points.max(0)).astype(int) + 1
        gy, gx = np.ogrid[y0:y1, x0:x1]
        a, b, c = tri
        den = (b[1]-c[1])*(a[0]-c[0]) + (c[0]-b[0])*(a[1]-c[1])
        if abs(den) < 1e-10:
            continue
        u = ((b[1]-c[1])*(gx+.5-c[0]) + (c[0]-b[0])*(gy+.5-c[1])) / den
        v = ((c[1]-a[1])*(gx+.5-c[0]) + (a[0]-c[0])*(gy+.5-c[1])) / den
        z = u*a[2] + v*b[2] + (1-u-v)*c[2]
        region = depth[y0:y1, x0:x1]
        visible = (u >= 0) & (v >= 0) & (u+v <= 1) & (z > region)
        region[visible] = z[visible]
        rgb[y0:y1, x0:x1][visible] = colour
    Image.fromarray(rgb).resize((1200,728), Image.Resampling.LANCZOS).save(folder/f'preview-{chip}.png')


if __name__ == '__main__':
    for chip in ('c3','c6'):
        render(sys.argv[1],chip)
