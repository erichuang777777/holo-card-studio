# Project a front and a back cut-out onto a skinned mesh and bake one texture (glTF axes: Y up, front +Z).
# args: in.blend front.png back.png out_prefix  F_s F_cx F_top  B_s B_cx B_top  height
import bpy, sys, bmesh
a=sys.argv[sys.argv.index('--')+1:]
blend,fimg,bimg,out=a[:4]; Fs,Fcx,Ft,Bs,Bcx,Bt,HT=map(float,a[4:11])
bpy.ops.wm.open_mainfile(filepath=blend)
me=bpy.data.objects['surgeon']; mesh=me.data
FI=bpy.data.images.load(fimg); BI=bpy.data.images.load(bimg)
Fw,Fh=FI.size; Bw,Bh=BI.size
for nm in ('bake','front','back'):
    if nm not in mesh.uv_layers: mesh.uv_layers.new(name=nm)
mw=me.matrix_world
uvF=mesh.uv_layers['front'].data; uvB=mesh.uv_layers['back'].data
for poly in mesh.polygons:
    for li in poly.loop_indices:
        p=mw@mesh.vertices[mesh.loops[li].vertex_index].co; x,y=p.x,p.z
        uvF[li].uv=((Fcx+x*Fs)/Fw, 1-(Ft+(HT-y)*Fs)/Fh)
        uvB[li].uv=((Bcx-x*Bs)/Bw, 1-(Bt+(HT-y)*Bs)/Bh)
# bake UV: smart project
mesh.uv_layers.active=mesh.uv_layers['bake']
bpy.context.view_layer.objects.active=me
for o in bpy.context.selected_objects: o.select_set(False)
me.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.004)
bpy.ops.object.mode_set(mode='OBJECT')
# projection material
mat=bpy.data.materials.new('proj'); mat.use_nodes=True; nt=mat.node_tree; N=nt.nodes; Lk=nt.links
for n in list(N): N.remove(n)
def tex(img,uv):
    u=N.new('ShaderNodeUVMap'); u.uv_map=uv; t=N.new('ShaderNodeTexImage'); t.image=img; t.extension='CLIP'
    Lk.new(u.outputs[0],t.inputs[0]); return t
tf=tex(FI,'front'); tb=tex(BI,'back')
geo=N.new('ShaderNodeNewGeometry'); sep=N.new('ShaderNodeSeparateXYZ'); Lk.new(geo.outputs['Normal'],sep.inputs[0])
mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-0.25; mr.inputs['From Max'].default_value=0.25
Lk.new(sep.outputs['Y'],mr.inputs['Value'])                           # Blender +Y = back
# back weight wb = clamp(normal_w * ba + (1-fa)) : use back where front image has nothing
inv=N.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; Lk.new(tf.outputs['Alpha'],inv.inputs[1])
m1=N.new('ShaderNodeMath'); m1.operation='MULTIPLY'; Lk.new(mr.outputs[0],m1.inputs[0]); Lk.new(tb.outputs['Alpha'],m1.inputs[1])
m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; Lk.new(inv.outputs[0],m2.inputs[0]); Lk.new(tb.outputs['Alpha'],m2.inputs[1])
wb=N.new('ShaderNodeMath'); wb.operation='ADD'; wb.use_clamp=True; Lk.new(m1.outputs[0],wb.inputs[0]); Lk.new(m2.outputs[0],wb.inputs[1])
mix=N.new('ShaderNodeMix'); mix.data_type='RGBA'; Lk.new(wb.outputs[0],mix.inputs[0]); Lk.new(tf.outputs['Color'],mix.inputs[6]); Lk.new(tb.outputs['Color'],mix.inputs[7])
# coverage: where neither image covers, fall back to the coat navy
cov=N.new('ShaderNodeMath'); cov.operation='MAXIMUM'; Lk.new(tf.outputs['Alpha'],cov.inputs[0]); Lk.new(tb.outputs['Alpha'],cov.inputs[1])
mix2=N.new('ShaderNodeMix'); mix2.data_type='RGBA'; Lk.new(cov.outputs[0],mix2.inputs[0]); mix2.inputs[6].default_value=(0.03,0.05,0.14,1); Lk.new(mix.outputs[2],mix2.inputs[7])
em=N.new('ShaderNodeEmission'); Lk.new(mix2.outputs[2],em.inputs[0]); o=N.new('ShaderNodeOutputMaterial'); Lk.new(em.outputs[0],o.inputs[0])
BK=bpy.data.images.new('surgeon_tex',2048,2048); bt=N.new('ShaderNodeTexImage'); bt.image=BK
bu=N.new('ShaderNodeUVMap'); bu.uv_map='bake'; Lk.new(bu.outputs[0],bt.inputs[0]); N.active=bt
mesh.materials.clear(); mesh.materials.append(mat)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=4
sc.render.bake.margin=8; sc.render.bake.use_selected_to_active=False
bpy.ops.object.bake(type='EMIT')
BK.filepath_raw=out+'_tex.png'; BK.file_format='PNG'; BK.save()
# final material: baked texture on the bake UV
fm=bpy.data.materials.new('surgeon'); fm.use_nodes=True; P=fm.node_tree.nodes['Principled BSDF']
t=fm.node_tree.nodes.new('ShaderNodeTexImage'); t.image=BK; u=fm.node_tree.nodes.new('ShaderNodeUVMap'); u.uv_map='bake'
fm.node_tree.links.new(u.outputs[0],t.inputs[0]); fm.node_tree.links.new(t.outputs['Color'],P.inputs['Base Color'])
P.inputs['Roughness'].default_value=0.6
mesh.materials.clear(); mesh.materials.append(fm)
mesh.uv_layers.remove(mesh.uv_layers['front']); mesh.uv_layers.remove(mesh.uv_layers['back'])
bpy.ops.wm.save_as_mainfile(filepath=out+'.blend')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=out+'.glb', export_format='GLB', export_skins=True, export_animations=False, export_yup=True, export_image_format='JPEG', export_jpeg_quality=88)
print('done')
