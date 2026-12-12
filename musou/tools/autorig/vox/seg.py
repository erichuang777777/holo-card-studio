# per-segment retarget of the textured scan into the hero rig's rest frame + surface sampling
import numpy as np, json
from PIL import Image
import os
R = os.environ.get('VOX_SRC', '.').rstrip('/') + '/'   # mesh.npz, joints.json, the baked texture (surgeon_tex_tex.png)
FV = 0.0125
d = np.load(R + 'mesh.npz'); V = d['v']; T = d['tris']; TUV = d['tuv']; W = d['W']; names = list(d['names'])
MJ = json.load(open(R + 'joints.json'))
RJ = {"hips":[0,0.9,0],"spine":[0,0.96,0],"chest":[0,1.16,0],"neck":[0,1.4,0],"head":[0,1.44,0],"upperArmR":[-0.235,1.36,-0.01],"foreArmR":[-0.235,1.07,-0.01],"handR":[-0.235,0.8,-0.01],"thighR":[-0.11,0.85,0],"shinR":[-0.11,0.41,0],"footR":[-0.11,-0.03,0],"upperArmL":[0.235,1.36,-0.01],"foreArmL":[0.235,1.07,-0.01],"handL":[0.235,0.8,-0.01],"thighL":[0.11,0.85,0],"shinL":[0.11,0.41,0],"footL":[0.11,-0.03,0]}
CHILD = {'upperArmR':'foreArmR','foreArmR':'handR','upperArmL':'foreArmL','foreArmL':'handL','thighR':'shinR','shinR':'footR','thighL':'shinL','shinL':'footL'}
REMAP = {'shoulderR':'chest','shoulderL':'chest','neck':'head'}

def rot_between(a, b):
    a = a / np.linalg.norm(a); b = b / np.linalg.norm(b); v = np.cross(a, b); c = a @ b
    K = np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
    return np.eye(3) + K + K @ K / (1 + c)

def xform(bone):
    if bone == 'coat': bone = 'hips'
    """→ f(p) mapping scan points into the bone's joint-local rest frame (rig units)."""
    h = np.array(MJ[bone])
    if bone in CHILD:
        md = np.array(MJ[CHILD[bone]]) - h; rd = np.array(RJ[CHILD[bone]]) - np.array(RJ[bone])
        Rm = rot_between(md, rd); s = np.linalg.norm(rd) / np.linalg.norm(md)
        ax = rd / np.linalg.norm(rd)
        def f(p):
            q = (p - h) @ Rm.T
            along = q @ ax
            return q + np.outer(along * (s - 1), ax)
        return f
    return lambda p: p - h

def tri_bones():
    dom = np.array([REMAP.get(n, n) for n in names])
    tw = W[T].sum(1)                       # (nt, nbones)
    # merge remapped groups
    out = {}
    for i, n in enumerate(names):
        k = REMAP.get(n, n); out.setdefault(k, np.zeros(len(T))); out[k] += tw[:, i]
    keys = list(out); M = np.stack([out[k] for k in keys], 1)
    return np.array(keys)[M.argmax(1)]

def sample(tris_idx, f, tex, step=FV * 0.35):
    P = V[T[tris_idx]]; UV = TUV[tris_idx]
    Q = np.stack([f(P[:, k]) for k in range(3)], 1)
    e = np.max(np.linalg.norm(Q - np.roll(Q, 1, 1), axis=2), 1)
    nsub = np.clip(np.ceil(e / step).astype(int), 1, 40)
    pts, uvs, nz, src = [], [], [], []
    n0 = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); n0 /= np.linalg.norm(n0, axis=1, keepdims=True) + 1e-12
    for n in np.unique(nsub):
        sel = np.where(nsub == n)[0]
        ii, jj = np.meshgrid(np.arange(n + 1), np.arange(n + 1)); m = ii + jj <= n
        a = (ii[m] / n)[None, :, None]; b = (jj[m] / n)[None, :, None]; c = 1 - a - b
        pts.append((Q[sel, 0][:, None] * c + Q[sel, 1][:, None] * a + Q[sel, 2][:, None] * b).reshape(-1, 3))
        uvs.append((UV[sel, 0][:, None] * c + UV[sel, 1][:, None] * a + UV[sel, 2][:, None] * b).reshape(-1, 2))
        orig = (P[sel, 0][:, None] * c + P[sel, 1][:, None] * a + P[sel, 2][:, None] * b).reshape(-1, 3)
        src.append(orig)
        nz.append(np.repeat(n0[sel], m.sum(), 0))
    pts = np.concatenate(pts); uvs = np.concatenate(uvs); nrm = np.concatenate(nz); src = np.concatenate(src)
    H, Wd = tex.shape[:2]
    px = np.clip((uvs[:, 0] * Wd).astype(int), 0, Wd - 1); py = np.clip(((1 - uvs[:, 1]) * H).astype(int), 0, H - 1)
    return pts, tex[py, px, :3].astype(np.float32), nrm, src

def seg_dist(p, a, b):
    a = np.array(a); b = np.array(b); ab = b - a
    t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1)
    return np.linalg.norm(p - (a + np.outer(t, ab)), axis=1)

def assign(r_leg=0.085, r_fore=0.06):
    """→ per-triangle bone ('' = dropped), with the scan's fused bits sorted out."""
    tb = tri_bones().astype(object)
    c = V[T].mean(1)
    tb[np.isin(tb, ['handL', 'handR'])] = ''                       # procedural gloves (weapon grips) replace the hands
    # the backpack's straps/edges that heat weights gave the arms
    arm = np.isin(tb, ['upperArmR', 'upperArmL', 'foreArmR', 'foreArmL'])
    tb[arm & (c[:, 2] < -0.13)] = 'chest'
    # the right forearm's fused 'paddle' and the left's shears stub: keep the sleeve round the bone only
    for s in 'RL':
        f = tb == 'foreArm' + s
        d = seg_dist(c, MJ['foreArm' + s], MJ['hand' + s])
        tb[f & (d > r_fore)] = ''
    # the coat skirt: below the belt, away from both legs → hips (rigid for now; chains later)
    leg = np.isin(tb, ['thighR', 'thighL', 'shinR', 'shinL', 'hips', 'spine'])
    dl = np.minimum.reduce([seg_dist(c, MJ['thigh' + s], MJ['shin' + s]) for s in 'RL'] +
                           [seg_dist(c, MJ['shin' + s], MJ['foot' + s]) for s in 'RL'])
    tb[leg & (dl > r_leg) & (c[:, 1] < 0.95)] = 'coat'
    return tb

def assign2(r_fore=0.065):
    """Capsule assignment: each triangle goes to the bone whose capsule (segment, radius) it is relatively closest to;
    the scan's skin weights fused sleeves, backpack and coat into the wrong bones."""
    c = V[T].mean(1); J = {k: np.array(v) for k, v in MJ.items()}
    caps = {
        'head': (J['neck'] + [0, 0.08, 0.02], J['head'] + [0, 0.14, 0.02], 0.11),
        'chest': (J['chest'] + [0, -0.02, -0.03], J['neck'] + [0, -0.08, -0.03], 0.16),
        'spine': (J['spine'] + [0, 0.02, 0], J['chest'] + [0, -0.04, 0], 0.15),
        'hips': (J['hips'] + [-0.06, -0.06, 0], J['hips'] + [0.06, -0.06, 0], 0.12),
    }
    for s in 'RL':
        caps['upperArm' + s] = (J['upperArm' + s], J['foreArm' + s], 0.075)
        caps['foreArm' + s] = (J['foreArm' + s], J['hand' + s], 0.065)
        caps['hand' + s] = (J['hand' + s], J['hand' + s] + (J['hand' + s] - J['foreArm' + s]) * 0.45, 0.06)
        caps['thigh' + s] = (J['thigh' + s], J['shin' + s], 0.095)
        caps['shin' + s] = (J['shin' + s], J['foot' + s], 0.075)
        caps['foot' + s] = (J['foot' + s] + [0, -0.06, 0], J['foot' + s] + [0, -0.06, 0.12], 0.07)
    keys = list(caps); D = np.stack([seg_dist(c, a, b) / r for a, b, r in caps.values()], 1)
    tb = np.array(keys, dtype=object)[D.argmin(1)]; dmin = D.min(1)
    tb[np.isin(tb, ['handL', 'handR'])] = ''
    back = (c[:, 2] < -0.12) & (c[:, 1] > 0.8) & (np.abs(c[:, 0]) < 0.3)
    armish = np.isin(tb, ['upperArmR', 'upperArmL', 'foreArmR', 'foreArmL']) & (dmin < 1.0)
    tb[back & ~armish & ~np.isin(tb, ['head'])] = 'chest'                  # the drainage module on the back
    legs = np.isin(tb, ['thighR', 'thighL', 'shinR', 'shinL', 'hips', 'spine'])
    tb[legs & (dmin > 1.0) & (c[:, 1] < 0.98)] = 'coat'          # the flared coat skirt: off the leg capsules
    near_arm = np.min([seg_dist(c, *caps[k][:2]) / caps[k][2] for k in ('foreArmR', 'foreArmL', 'handR', 'handL')], 0)
    tb[(tb == 'coat') & (near_arm < 1.8) & (c[:, 1] > 0.75)] = ''  # the fused tools hanging off the hands
    tb[(tb == 'coat') & (c[:, 0] > 0.3)] = ''                       # the shears blade the scan grew by the left leg
    tb[tb == 'head'] = ''                                          # the hand-built head (crisp face, glasses) stays
    for s in 'RL':                                               # forearms: the sleeve round the bone, not the fused tools
        f = tb == 'foreArm' + s
        tb[f & (seg_dist(c, J['foreArm' + s], J['hand' + s]) > r_fore)] = ''
    return tb
