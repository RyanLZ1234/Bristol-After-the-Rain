"""Northern extension of the Bristol base. No GIS import at Blender runtime.

Grid-aligned limits avoid cutting through T40's stone bridge, stationing,
Wills forecourt, graded Merchant Venturers steps or surveyed shop aprons.
No destructive edits to the legacy surface caches.
"""
from pathlib import Path
import json
from functools import lru_cache
import numpy as np
CACHE=Path(__file__).resolve().parent/'precinct'
Y_LIMIT=640
# Grid breaks follow the *back* of Woodland Road. The earlier join at
# 220/170 ran four times through the carriageway, replacing parts of its
# 8.86 m profile with the old 7 m one. Leave the graded stair flights and
# the Wills / University Gate forecourts on their original substrate.
BANDS=((-750,-460,50),(-460,-340,220),(-340,-330,210),(-330,-320,200),
       (-320,-300,190),(-300,-290,170),(-290,-280,160),(-280,-270,150),
       (-270,-260,140),(-260,-250,130),(-250,-240,120),(-240,-230,110),
       (-230,-190,80),(-190,220,40))
RETAIN={36990873,175420187,175488942,483814489}
def inside(x,y):
    return y<Y_LIMIT and any(a<=x<b and y>=t for a,b,t in BANDS)
def mask(x,y):
    return np.logical_or.reduce([(x>=a)&(x<b)&(y>=t)&(y<Y_LIMIT) for a,b,t in BANDS])

@lru_cache(None)
def inventory():
    return json.loads((CACHE/'roofs.json').read_text(encoding='utf8'))
@lru_cache(None)
def plots():
    return frozenset(item['i'] for item in inventory()['plots'])
@lru_cache(None)
def bundle():
    """Pin both ground and boundary arrays for the lifetime of a build.
    A concurrent GIS publication cannot switch to new edges late in assembly.
    """
    from io import BytesIO
    from hashlib import sha256
    rows=json.loads((CACHE/'streets.json').read_text(encoding='utf8'))
    buf=(CACHE/'surface.npz').read_bytes()
    signature=sha256(buf).hexdigest()
    if rows.get('surface_hash',signature)!=signature:
        raise ValueError('Street and terrain caches are from different preparations')
    with np.load(BytesIO(buf)) as src:
        ground=dict(src)
    print('Street surface snapshot',signature[:16],len(rows['ramps']),len(ground['edges']),flush=True)
    return rows,ground

def street():return bundle()[0]
def surface():return bundle()[1]

def insert(d):
    """Overlay on disjoint triangles. Entries for streets are kept in the
    recognised national-grid batches so navigation and decals use them too."""
    source=surface()
    for name in ('asphalt','concrete','paving','water','grass'):
        V,F=name+'V',name+'F'
        v,f=d[V],d[F]
        q=v[f,:2].mean(1)
        keep=~mask(*q.T)
        added=source[F]
        d[V]=np.vstack((v,source[V]))
        d[F]=np.vstack((f[keep],added+len(v)))
        if name=='concrete':
            d['concretePart']=np.r_[np.zeros(keep.sum(),'u1'),source['parts']]
            import brown_axis
            brown_axis.bed(d[V])
    return d

@lru_cache(None)
def gardens():
    return json.loads((CACHE/'gardens.json').read_text(encoding='utf8'))
