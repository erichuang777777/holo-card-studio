import bpy, sys, math, mathutils
a=sys.argv[sys.argv.index('--')+1:]; src,out=a[0],a[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
if src.endswith('.ply'): bpy.ops.wm.ply_import(filepath=src); 
else: bpy.ops.import_scene.gltf(filepath=src)
sc=bpy.context.scene; objs=[o for o in sc.objects if o.type=='MESH']
if src.endswith('.ply'):
    for o in objs: o.rotation_euler=(math.radians(90),0,0)  # Y-up -> Z-up like glTF importer
bpy.context.view_layer.update()
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=16; sc.cycles.use_denoising=False
mat=bpy.data.materials.new('clay'); mat.use_nodes=True; mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.7,0.7,0.72,1)
for o in objs:
    if o.type=='MESH' and not o.data.materials: o.data.materials.append(mat)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0.35
sc.render.resolution_x=500; sc.render.resolution_y=800
pts=[o.matrix_world@v.co for o in objs for v in o.data.vertices]
mn=mathutils.Vector([min(p[i] for p in pts) for i in range(3)]); mx=mathutils.Vector([max(p[i] for p in pts) for i in range(3)])
c=(mn+mx)/2; h=mx.z-mn.z
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=h*1.08
co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
L=bpy.data.lights.new('s','SUN'); L.energy=4; lo=bpy.data.objects.new('s',L); sc.collection.objects.link(lo)
views=[('front',0),('side',90),('back',180),('three',-35)]
for name,ang in views:
    t=math.radians(ang)
    # front = looking from -Y toward +Y (glTF +Z front -> Blender -Y)
    d=mathutils.Vector((math.sin(t),-math.cos(t),0))*6
    co.location=c+d; co.rotation_euler=(math.radians(90),0,t)
    lo.rotation_euler=(math.radians(55),0,t+math.radians(25))
    sc.render.filepath=f'{out}_{name}.png'; bpy.ops.render.render(write_still=True)
