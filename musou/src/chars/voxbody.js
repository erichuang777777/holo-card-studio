// A scanned voxel body: a 3D scan re-voxelised offline at the fine body voxel (chars/parts.js FV) and split per rig
// joint (tool: musou/tools/autorig/vox/). Each joint's voxels are authored in that joint's rest frame, exactly like a
// hand-built def-kit part, so they hang on the joint as plain meshes: no skinning, no retarget. The coat skirt below
// the belt comes as panels of chain links (hero/secondary.js spring chains): coatChains() lays the chains out when the
// officer's secondary motion is built, with empty links; the loader fills them in.
// File: { fv, pal: ['rrggbb', ...], parts: { joint: voxels }, coat: [panel: [link: voxels] | null] }, voxels = base64
// of (int8 x, int8 y, int8 z, uint8 palette index) × n; link voxels are in the link's own frame (−Y along the chain).
// It lives under assets/ (git-ignored: real likenesses stay out of the repo) and loads asynchronously; until it
// arrives, or if it is missing, the hand-built voxel body stays. Off with ?vox=0; ?glb (glbskin.js) takes precedence.
import * as THREE from 'three';
import { vox, B } from '../hero/model.js';

export const voxWanted = () => typeof location !== 'undefined' && typeof fetch !== 'undefined'
  && new URLSearchParams(location.search).get('vox') !== '0' && !new URLSearchParams(location.search).has('glb');

/** Decode one voxel list into vox() boxes. */
function boxes(b64, pal) {
  const raw = Uint8Array.from(atob(b64), (ch) => ch.charCodeAt(0)), s = new Int8Array(raw.buffer), out = [];
  for (let i = 0; i < raw.length; i += 4) {
    const x = s[i], y = s[i + 1], z = s[i + 2];
    out.push(B([x, y, z], [x + 1, y + 1, z + 1], pal[raw[i + 3]]));
  }
  return out;
}

/** Swap a live geometry's contents (the chain meshes keep their geometry objects). */
function refill(geo, src) { geo.dispose(); geo.copy(src); }

// chain layouts waiting for (or already given) the scan: { coat: [[geo × links] per panel], hand: [geo] }
const pending = new Set();
let loaded = null;

function fill(set, data) {
  const pal = data.pal.map((h) => parseInt(h, 16));
  set.coat.forEach((links, k) => links.forEach((geo, i) => {
    const b64 = data.coat?.[k]?.[i];
    if (b64) refill(geo, vox(boxes(b64, pal), data.fv, { jitter: 0.035, ao: 0.3 }));
  }));
  for (const geo of set.hand) refill(geo, new THREE.BufferGeometry());   // the hand-built coat tails make way
}

/**
 * Chain specs for the scanned coat: one chain per panel of `layout` ({ anchor, rest, face, len } on joint, n links),
 * links empty until the scan loads; `handChains` (hand-built chains this coat replaces) are emptied then.
 * → chainSet specs (hero/secondary.js)
 */
export function coatChains(joint, layout, n, opts, handChains = []) {
  if (!voxWanted()) return handChains;
  const set = { coat: layout.map(() => []), hand: [] };
  const specs = layout.map((p, k) => ({
    joint, n, ...opts, ...p,
    seg: (i) => { const g = new THREE.BufferGeometry(); set.coat[k][i] = g; return g; },
  }));
  const hand = handChains.map((c) => ({ ...c, seg: (i, nn) => { const g = c.seg(i, nn); set.hand.push(g); return g; } }));
  if (loaded) queueMicrotask(() => fill(set, loaded));
  else pending.add(set);
  return [...hand, ...specs];
}

/** Load url and hang its parts on the rig's joints with material; hide(true) once they are in. → { meshes, ready } */
export function attachVox(rig, url, { material, hide, jitter = 0.035 } = {}) {
  const st = { ready: false, meshes: {} };
  fetch(url).then((r) => (r.ok ? r.json() : Promise.reject(new Error(r.status)))).then((data) => {
    const pal = data.pal.map((h) => parseInt(h, 16));
    for (const [joint, b64] of Object.entries(data.parts)) {
      const j = rig.joints[joint];
      if (!j) continue;
      const mesh = new THREE.Mesh(vox(boxes(b64, pal), data.fv, { jitter }), material);
      mesh.name = 'vox_' + joint; mesh.castShadow = true; mesh.receiveShadow = true;
      j.add(mesh);
      st.meshes[joint] = mesh;
    }
    loaded = data;
    for (const set of pending) fill(set, data);
    pending.clear();
    st.ready = true;
    hide?.(true);
  }).catch((e) => console.info('voxbody: no scanned body at', url, '— keeping the hand-built one;', e.message));
  return st;
}
