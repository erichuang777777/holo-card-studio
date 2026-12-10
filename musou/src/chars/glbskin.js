// A skinned GLB body driven by the procedural hero rig (src/hero/rig.js).
// The GLB's skeleton uses the rig's joint names (hips, spine, chest, neck, head, shoulder/upperArm/foreArm/hand R|L,
// thigh/shin/foot R|L), with bones placed on the mesh's own anatomy in its bind pose (tools: musou/tools/autorig/).
// Every frame, after the rig pass, each bone takes its joint's rotation away from the rig rest pose:
//   rig rest = every joint rotation zero, so a joint's world rotation relative to the rig root IS its delta;
//   bone world (relative to the GLB root) = delta × bone bind world.
// The hips bone also takes the hips joint's translation away from its rest height. The GLB root sits on the rig root,
// so yaw, position and the officer's body scale come for free.
// The GLB loads asynchronously; until it arrives (or if it fails) the voxel body stays visible.
// Opt-in: index.html?glb=1 (the file lives under assets/, which is git-ignored: real likenesses stay out of the repo).
import * as THREE from 'three';

const HIPS_REST = new THREE.Vector3(0, 0.9, 0);
const _rootQ = new THREE.Quaternion(), _q = new THREE.Quaternion(), _pq = new THREE.Quaternion(), _v = new THREE.Vector3(), _m = new THREE.Vector3();

export const glbWanted = () => typeof location !== 'undefined' && new URLSearchParams(location.search).has('glb');

/** Attach the skinned GLB at url to the rig; hide(true) hides the voxel body once it is in. → { update() } */
export function attachGlb(rig, url, { hide, material } = {}) {
  const st = { ready: false, bones: [], hips: null, hipsBind: new THREE.Vector3() };
  // the loader is imported only when a GLB is wanted (and so the headless checks never resolve three/addons)
  import('three/addons/loaders/GLTFLoader.js').then(({ GLTFLoader }) => new GLTFLoader().load(url, (gltf) => {
    const root = gltf.scene;
    root.updateMatrixWorld(true);
    let skinned = null;
    root.traverse((o) => { if (o.isSkinnedMesh) skinned = o; });
    if (!skinned) { console.warn('glbskin: no skinned mesh in', url); return; }
    if (material) skinned.material = material(skinned.material);
    skinned.castShadow = true; skinned.receiveShadow = true;
    skinned.frustumCulled = false;
    // bind world rotation of every bone relative to the GLB root, in parent-first order
    const inv = new THREE.Quaternion().copy(root.getWorldQuaternion(new THREE.Quaternion())).invert();
    skinned.skeleton.bones.forEach((b) => {
      const joint = rig.joints[b.name];
      if (!joint) return;
      st.bones.push({ b, joint, bind: inv.clone().multiply(b.getWorldQuaternion(new THREE.Quaternion())) });
    });
    st.bones.sort((a, c) => depth(a.b) - depth(c.b));
    st.hips = skinned.skeleton.bones.find((b) => b.name === 'hips') || null;
    if (st.hips) st.hips.getWorldPosition(st.hipsBind).applyMatrix4(new THREE.Matrix4().copy(root.matrixWorld).invert());
    st.root = root;
    rig.root.add(root);
    st.ready = true;
    hide?.(true);
  }, undefined, (e) => console.warn('glbskin: load failed', url, e)));

  return {
    get ready() { return st.ready; },
    /** Call after the rig is posed and its matrices are current. */
    update() {
      if (!st.ready) return;
      const R = rig.root;
      R.getWorldQuaternion(_rootQ);
      const rootInv = _rootQ.clone().invert();
      if (st.hips) {
        // hips joint position relative to the rig root (rig units) minus its rest height → added to the bone's bind
        const j = rig.joints.hips;                          // (hips is a direct child of the rig root)
        _v.copy(st.hipsBind).add(_m.copy(j.position).sub(HIPS_REST));
        st.root.localToWorld(_v);
        st.hips.parent.updateMatrixWorld(true);
        st.hips.position.copy(st.hips.parent.worldToLocal(_v));
      }
      for (const e of st.bones) {
        e.joint.getWorldQuaternion(_q);
        _q.premultiply(rootInv);                            // joint delta from rest, in the rig root frame
        _q.multiply(e.bind);                                // desired bone rotation in the GLB root frame
        _q.premultiply(_rootQ);                             // → world (the GLB root carries no rotation of its own)
        e.b.parent.getWorldQuaternion(_pq);
        e.b.quaternion.copy(_pq.invert().multiply(_q));
        e.b.updateMatrixWorld(true);
      }
    },
  };
}

function depth(o) { let d = 0; while (o.parent) { d++; o = o.parent; } return d; }
