"""NumPy-only projections onto the ICGC belfry geometry, validated near 38–50 metres.
Do not use these corrected lenses for the unchanged 9of9 mesh. Its UV data remain valid.
"""
from functools import lru_cache
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent

@lru_cache(None)
def calib(name='Sf_gp'):
    """Load a corrected camera in upper church axes. Photo paths start at work/qa/pedra."""
    with np.load(here/'icgc'/f'{name}.npz',allow_pickle=False) as a:
        return {k:a[k] for k in a.files}

@lru_cache(None)
def _registration():
    with np.load(here/'transform.npz',allow_pickle=False) as a:
        return a['portal_to_icgc'],a['icgc_to_portal']

def _affine(xyz,T):
    return np.asarray(xyz)@T[:3,:3].T+T[:3,3]

def to_icgc(portal_xyz):
    """Express a reference point in the ICGC frame."""
    return _affine(portal_xyz,_registration()[0])

def to_portal(icgc_xyz):
    """Express an ICGC reference point in the original 9of9 registration."""
    return _affine(icgc_xyz,_registration()[1])

def project(xyz,name='Sf_gp',return_z=False):
    """World metres to native pixels from the top left. Optional depth in camera metres."""
    a=calib(str(name))
    q=np.asarray(xyz)@a['R'].T+a['t']
    uv=q[...,:2]/q[...,2:]
    r2=(uv**2).sum(axis=-1,keepdims=True)
    k1,k2=a['D'][:2]
    px=uv*(1.+r2*(k1+k2*r2))*a['K'][0,0]+a['K'][:2,2]
    return (px,q[...,2]) if return_z else px

def photo_uv(xyz,name='Sf_gp'):
    """Return texture UVs from bottom left and a frustum test. Scene occlusion is separate."""
    a=calib(str(name))
    pix,z=project(xyz,name,True)
    uv=(pix+.5)/[a['w'],a['h']]
    uv[...,1]=1.-uv[...,1]
    inside=((uv>=0.)&(uv<=1.)).all(axis=-1)&(z>.8)
    return uv,inside

def unproject(xy,x,name='Sf_gp'):
    """Intersect a ray through native pixels with world X=x. Supports broadcastable arrays."""
    a=calib(str(name))
    q=(np.asarray(xy)-a['K'][:2,2])/a['K'][0,0]
    uv=q.copy()
    k1,k2=a['D'][:2]
    for _ in range(20):
        r2=(uv**2).sum(axis=-1,keepdims=True)
        uv=q/(1.+r2*(k1+k2*r2))
    ray=np.concatenate((uv,np.ones_like(uv[...,:1])),axis=-1)@a['R']
    return a['C']+ray*((np.asarray(x)-a['C'][0])/ray[...,0])[...,None]
