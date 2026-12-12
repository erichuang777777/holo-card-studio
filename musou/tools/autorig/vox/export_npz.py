# Export the rigged, textured scan (projtex.py output .blend) for the voxeliser: game-axis vertices, triangles,
# per-corner UVs and skin weights → .npz.  Run: python3 export_npz.py -- surgeon_tex.blend mesh.npz
import bpy, numpy as np, sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[-2])
ob = [o for o in bpy.data.objects if o.type=='MESH'][0]
me = ob.data
M = np.array(ob.matrix_world)
n = len(me.vertices)
co = np.zeros(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1,3)
co = (np.c_[co, np.ones(n)] @ M.T)[:, :3]
game = np.c_[co[:,0], co[:,2], -co[:,1]]
me.calc_loop_triangles()
tris = np.array([t.vertices[:] for t in me.loop_triangles])
tl = np.array([t.loops[:] for t in me.loop_triangles])
print('uv layers', [u.name for u in me.uv_layers], 'active', me.uv_layers.active.name)
uvl = me.uv_layers.active.data
uv = np.zeros(len(uvl)*2); uvl.foreach_get('uv', uv); uv = uv.reshape(-1,2)
names = [g.name for g in ob.vertex_groups]
W = np.zeros((n, len(names)), np.float32)
for v in me.vertices:
    for g in v.groups: W[v.index, g.group] = g.weight
for m in me.materials:
    for nd in m.node_tree.nodes:
        if nd.type=='TEX_IMAGE': print('img', nd.image.name, nd.image.filepath, nd.image.size[:])
np.savez(sys.argv[-1], v=game, tris=tris, tuv=uv[tl], W=W, names=np.array(names))
print(n, len(tris), names)
