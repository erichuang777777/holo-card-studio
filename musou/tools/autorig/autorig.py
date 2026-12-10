import bpy, sys, json, math, mathutils
a=sys.argv[sys.argv.index('--')+1:]; src,jf,out=a
J={k:mathutils.Vector((v[0],-v[2],v[1])) for k,v in json.load(open(jf)).items()}  # glTF Y-up -> Blender Z-up
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.ply_import(filepath=src)
me=bpy.context.selected_objects[0]; me.name='surgeon'
me.rotation_euler=(math.radians(90),0,0); bpy.ops.object.transform_apply(rotation=True)
bpy.ops.object.shade_smooth()
arm=bpy.data.armatures.new('rig'); ao=bpy.data.objects.new('rig',arm); bpy.context.collection.objects.link(ao)
bpy.context.view_layer.objects.active=ao; bpy.ops.object.mode_set(mode='EDIT')
par={'hips':'root','spine':'hips','chest':'spine','neck':'chest','head':'neck'}
tail={'root':J['hips']*0+mathutils.Vector((0,0.0,0.2)),'hips':J['spine'],'spine':J['chest'],'chest':J['neck'],'neck':J['head'],'head':J['head']+mathutils.Vector((0,0,0.2))}
for s in 'RL':
    par.update({'shoulder'+s:'chest','upperArm'+s:'shoulder'+s,'foreArm'+s:'upperArm'+s,'hand'+s:'foreArm'+s,'thigh'+s:'hips','shin'+s:'thigh'+s,'foot'+s:'shin'+s})
    tail['shoulder'+s]=J['upperArm'+s]; tail['upperArm'+s]=J['foreArm'+s]; tail['foreArm'+s]=J['hand'+s]
    d=(J['hand'+s]-J['foreArm'+s]).normalized(); tail['hand'+s]=J['hand'+s]+d*0.09
    tail['thigh'+s]=J['shin'+s]; tail['shin'+s]=J['foot'+s]; tail['foot'+s]=J['foot'+s]+mathutils.Vector((0,-0.14,-0.06))
eb={}
for k in ['root','hips','spine','chest','neck','head']+[p+s for s in 'RL' for p in ['shoulder','upperArm','foreArm','hand','thigh','shin','foot']]:
    b=arm.edit_bones.new(k); b.head=J[k]; b.tail=tail[k]; eb[k]=b
for k,p in par.items(): eb[k].parent=eb[p]; eb[k].use_connect=False
eb['root'].tail=mathutils.Vector((0,0,0.2))
for k in ['root']: eb[k].use_deform=False
bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='DESELECT'); me.select_set(True); ao.select_set(True); bpy.context.view_layer.objects.active=ao
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
vg=me.vertex_groups; empty=0
import collections
cnt=collections.Counter()
for v in me.data.vertices:
    if not v.groups: empty+=1
    else:
        g=max(v.groups,key=lambda g:g.weight); cnt[vg[g.group].name]+=1
print('unweighted',empty,'of',len(me.data.vertices)); print(dict(cnt))
bpy.ops.wm.save_as_mainfile(filepath=out+'.blend')
bpy.ops.export_scene.gltf(filepath=out+'.glb', export_format='GLB', use_selection=False, export_skins=True, export_animations=False, export_yup=True)
