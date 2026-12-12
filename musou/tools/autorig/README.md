# autorig: image-to-3D body → skinned GLB on the hero rig

Headless Blender (`pip install bpy`, Python 3.13) scripts that turn an image-to-3D mesh (e.g. a Hunyuan3D white mesh)
into `assets/models/<id>.glb`, skinned to bones named after the rig joints in `src/hero/rig.js`. At runtime
`src/chars/glbskin.js` copies each joint's rotation (relative to the rig rest pose) onto its bone, so every existing
clip, combo and Musou drives the new body unchanged. The GLB and all source images stay out of git (`.gitignore`).

Run each script as `python3 -I -c "import sys;sys.argv=['x','--',ARGS...];exec(open('SCRIPT').read())"`.

1. Clean the mesh (cut stray parts, fill holes), scale it to 1.69 rig units tall with the feet on y = 0, and centre
   the head on x = z = 0 (glTF axes: Y up, front +Z). Keep it as a PLY.
2. `dec.py in.ply out.ply 0.15`: decimate (target 30–50k triangles).
3. Put the joint pivots in `joints.json` (glTF axes, rig units), read off front/side views of the mesh.
4. `autorig.py dec.ply joints.json out`: armature + automatic (heat) weights → `out.blend`, `out.glb`.
5. `fixw2.py out.blend out2 8`: backpack weights to the chest, smooth all groups, limit 4, normalise.
6. `posetest.py out2.blend pt`: Cycles renders of test poses, to check the weights.
7. `projtex.py out2.blend front.png back.png out3 Fs Fcx Ftop Bs Bcx Btop 1.69`: project a front and a back cut-out
   (alignment: px per unit, head-centre x, head-top y — fit them by silhouette IoU against the mesh's front view)
   onto the mesh and bake one 2048 texture on a smart-UV map. No external service: the likeness never leaves the machine.
   The sides get no direct view and stretch.
8. Copy `out3.glb` to `assets/models/<id>.glb`; open `viewer.html?char=<id>&glb` (or `index.html?glb`).

## 9. Voxel body (the default in game)

The art direction keeps every officer in fine voxels, so the scan is re-voxelised rather than shown smooth
(`vox/`, Python + numpy/scipy; no external service):

1. `python3 vox/export_npz.py -- surgeon_tex.blend mesh.npz` — vertices (game axes), triangles, UVs, skin weights.
2. `VOX_SRC=<dir with mesh.npz, joints.json, surgeon_tex_tex.png> python3 vox/build.py 0 1.1 3`
   - each triangle goes to the bone whose capsule it sits in (the scan's heat weights fused sleeves, backpack and
     coat), the hands and the tools fused to them are dropped (the hand-built gloves hold the game's weapons), the
     scan head is dropped (the hand-built head keeps the crisp face and glasses);
   - each limb segment is turned and stretched onto the hero rig's rest bones (src/hero/rig.js DIM), so the gloves
     land on the weapon grips;
   - surface samples → FV (0.0125 m) voxels per joint, smoothed, sideways faces coloured from the nearest front- or
     back-facing voxel of the same layer, matched to the hand-built surgeon's design colours, a mode filter, the
     largest component kept;
   - the coat below the belt becomes 6 panels × 4 chain links (printed layout → `COAT` in src/chars/surgeon/kit.js).
3. Copy `surgeon-vox.json` to `musou/assets/models/` (git-ignored). `src/chars/voxbody.js` loads it by default;
   `?vox=0` shows the hand-built body, `?glb` the smooth skinned GLB.
