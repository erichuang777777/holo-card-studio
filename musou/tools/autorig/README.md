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
