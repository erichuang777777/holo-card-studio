# voxelise the retargeted scan per joint at FV; colours: texture, sideways faces filled from the nearest front/back
# facing voxel of the same layer; a k-means palette; → surgeon-vox.json (git-ignored asset)
import numpy as np, json, base64, sys
from scipy import ndimage
from seg import *
tex = np.asarray(Image.open(R + 'surgeon_tex_tex.png').convert('RGB'))
tb = assign2()
parts = {}
allc = []
for b in [x for x in np.unique(tb) if x]:
    joint = 'hips' if b == 'coat' else b
    sel = np.where(tb == b)[0]
    p, col, nrm, src = sample(sel, xform(b), tex)
    ijk = np.floor(p / FV).astype(int)
    lo = ijk.min(0) - 1; sh = ijk.max(0) - lo + 2
    key = np.ravel_multi_index((ijk - lo).T, sh)
    n = np.bincount(key, minlength=np.prod(sh)).reshape(sh)
    csum = np.stack([np.bincount(key, col[:, k], np.prod(sh)) for k in range(3)], -1).reshape(*sh, 3)
    nz = np.bincount(key, nrm[:, 2], np.prod(sh)).reshape(sh)
    surf = n > 0
    C = np.zeros((*sh, 3)); C[surf] = csum[surf] / n[surf, None]
    NZ = np.zeros(sh); NZ[surf] = nz[surf] / n[surf]
    # smooth the scan's speckle: mean of the surface neighbours (3×3×3), twice
    for _ in range(2):
        k = np.ones((3, 3, 3))
        w = ndimage.convolve(surf.astype(float), k, mode='constant')
        acc = np.stack([ndimage.convolve(C[..., i] * surf, k, mode='constant') for i in range(3)], -1)
        C[surf] = acc[surf] / w[surf, None]
    # sideways surface voxels: nearest confidently front/back facing voxel in the same y layer
    conf = surf & (np.abs(NZ) > 0.45)
    for j in range(sh[1]):
        cl, sl = conf[:, j, :], surf[:, j, :]
        if not cl.any() or not (sl & ~cl).any(): continue
        dist, (ii, kk) = ndimage.distance_transform_edt(~cl, return_indices=True)
        side = sl & ~cl & (dist < 8)
        C[:, j, :][side] = C[ii[side], j, kk[side]]
    # solid: close small holes, fill the inside; inner voxels take the nearest surface colour (cut ends of a turned limb)
    solid = ndimage.binary_fill_holes(ndimage.binary_closing(surf, iterations=1)) | surf
    _, idx = ndimage.distance_transform_edt(~surf, return_indices=True)
    inner = solid & ~surf
    C[inner] = C[tuple(i[inner] for i in idx)]
    vox_ijk = np.argwhere(solid) + lo
    parts.setdefault(b if b == 'coat' else joint, []).append((vox_ijk, C[solid]))
    allc.append(C[surf])
    print(b, joint, solid.sum(), surf.sum())
# palette: the hand-built surgeon's design colours (surgeon/model.js C); scan colours are matched after a
# brightness lift (the projected sheet is darker than the in-game albedo)
DES = [0x1f2a52, 0x141b38, 0x2e3c70, 0x15161a, 0x24262c, 0xeef0f2, 0xc2c8d0, 0xa6b0bc, 0x6a7480, 0x1a9a52, 0x9ee8c4]
cent = np.array([[(h >> 16) & 255, (h >> 8) & 255, h & 255] for h in DES], float)
X = np.concatenate(allc); LIFT = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
NAVY, NAVYD, NAVYL, BLACK, BLACKL, ARMOR, ARMORD, SILVER, SILVERD = range(9)
def lab_of(col):
    """Hue-aware match: blue → the navy family, neutral → black / silver / white armour by brightness."""
    c = np.clip(col * LIFT, 0, 255); r, g, bl = c.T; lum = c.mean(1)
    blue = (bl - r > 14) & (bl >= g)
    lab = np.where(blue, np.where(lum < 38, NAVYD, np.where(lum < 85, NAVY, NAVYL)),
          np.where(lum < 40, BLACK, np.where(lum < 70, BLACKL, np.where(lum < 115, SILVERD, np.where(lum < 150, SILVER, np.where(lum < 185, ARMORD, ARMOR))))))
    return lab
out = {'fv': FV, 'pal': ['%06x' % (int(r) << 16 | int(g) << 8 | int(b)) for r, g, b in np.clip(cent, 0, 255)], 'parts': {}}
tot = 0
for joint, lst in sorted(parts.items(), key=lambda kv: kv[0] == 'coat'):
    ijk = np.concatenate([a for a, _ in lst]); col = np.concatenate([c for _, c in lst])
    # coat and hips share a joint: one voxel per cell (later wins)
    _, u = np.unique(ijk, axis=0, return_index=True); ijk, col = ijk[u], col[u]
    lab = lab_of(col)
    # drop specks: components under 40 voxels
    lo0 = ijk.min(0); sh0 = ijk.max(0) - lo0 + 1; occ = np.zeros(sh0, bool); occ[tuple((ijk - lo0).T)] = True
    cc, ncc = ndimage.label(occ, np.ones((3, 3, 3))); sz = np.bincount(cc.ravel())
    sz[0] = 0; keep = cc[tuple((ijk - lo0).T)] == sz.argmax(); ijk, lab = ijk[keep], lab[keep]
    # mode filter over the 26-neighbourhood: lone voxels take their neighbours' colour
    lo = ijk.min(0) - 1; sh = ijk.max(0) - lo + 2
    G = np.full(sh, -1); G[tuple((ijk - lo).T)] = lab
    def mode(v):
        v = v[v >= 0].astype(int); return np.bincount(v).argmax() if len(v) else -1
    M = ndimage.generic_filter(G, mode, size=3, mode='constant', cval=-1)
    for _ in range(int(sys.argv[3]) if len(sys.argv) > 3 else 2):
        M = np.where(G >= 0, ndimage.generic_filter(np.where(G >= 0, M, -1), mode, size=3, mode='constant', cval=-1), -1)
    lab = M[tuple((ijk - lo).T)]
    assert np.abs(ijk).max() < 127
    raw = np.c_[ijk.astype(np.int8).view(np.uint8), lab.astype(np.uint8)].astype(np.uint8).tobytes()
    if joint == 'coat': out['_coat'] = (ijk, lab); continue
    out['parts'][joint] = base64.b64encode(raw).decode()
    tot += len(ijk)

# ---- coat panels → spring chains (layout fixed in surgeon/kit.js COAT; printed here to paste)
def enc(ijk, lab):
    return base64.b64encode(np.c_[ijk.astype(np.int8).view(np.uint8), lab.astype(np.uint8)].astype(np.uint8).tobytes()).decode()
cij, clab = out.pop('_coat')
P = cij * FV + FV / 2                                   # hips frame (m)
TOP = -0.13; NL = 4
rigid = P[:, 1] > TOP
hb = base64.b64decode(out['parts']['hips']); hips_raw = np.frombuffer(hb, np.uint8).reshape(-1, 4)
out['parts']['hips'] = base64.b64encode(hb + bytes(np.c_[cij[rigid].astype(np.int8).view(np.uint8), clab[rigid]].astype(np.uint8).tobytes())).decode()
ang = np.degrees(np.arctan2(P[:, 0], P[:, 2]))           # 0 = front, +90 = left
SECT = [(0, 60), (60, 120), (120, 180), (-60, 0), (-120, -60), (-180, -120)]
chains, js = [], []
for k, (a0, a1) in enumerate(SECT):
    m = ~rigid & (ang >= a0) & (ang < a1)
    if m.sum() < 50: chains.append(None); continue
    Q, L = P[m], clab[m]
    top = Q[Q[:, 1] > TOP - 0.04].mean(0); bot = Q[Q[:, 1] < Q[:, 1].min() + 0.06].mean(0)
    anchor = np.round([top[0], TOP, top[2]], 3); rest = bot - anchor; ln = np.linalg.norm(rest); rest = np.round(rest / ln, 2)
    seg = round(float(ln) / NL + 0.005, 3)
    mid = np.radians((a0 + a1) / 2); face = np.round([np.sin(mid), 0, np.cos(mid)], 2)
    # link frames at rest: Y = -rest, Z = face ⟂ Y, X = Y × Z
    r = rest / np.linalg.norm(rest); Y = -r; Z = face - Y * (face @ Y); Z /= np.linalg.norm(Z); X = np.cross(Y, Z)
    t = (Q - anchor) @ r; links = []
    for i in range(NL):
        sel = (t >= i * seg) & (t < (i + 1) * seg) if i < NL - 1 else (t >= i * seg)
        if i == 0: sel |= t < 0
        loc = (Q[sel] - (anchor + r * seg * i)) @ np.stack([X, Y, Z], 1)
        ij = np.floor(loc / FV).astype(int)
        ij, u = np.unique(ij, axis=0, return_index=True)
        links.append(enc(ij, L[sel][u]))
    chains.append(links)
    js.append(f"  {{ anchor: {anchor.tolist()}, rest: {rest.tolist()}, face: {face.tolist()}, len: {seg} }},   // {a0}..{a1}°")
out['coat'] = chains
print('\n'.join(js))
json.dump(out, open(os.environ.get('VOX_OUT', 'surgeon-vox.json'), 'w'))
print('voxels', tot)
