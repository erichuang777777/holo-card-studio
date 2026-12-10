import bpy, sys
a=sys.argv[sys.argv.index('--')+1:]; blend,out,reps=a[0],a[1],int(a[2])
bpy.ops.wm.open_mainfile(filepath=blend)
me=bpy.data.objects['surgeon']; vg=me.vertex_groups
arm=set(p+s for s in 'RL' for p in ['shoulder','upperArm','foreArm','hand'])
chest=vg['chest']; n=0
for v in me.data.vertices:
    p=me.matrix_world@v.co; gx,gy,gz=p.x,p.z,-p.y
    if gy>1.0 and gz<-0.2:   # backpack, well behind the shoulder line
        w={vg[g.group].name:g.weight for g in v.groups}
        mv=sum(x for k,x in w.items() if k in arm)
        if mv>0:
            for k in arm:
                if k in w: vg[k].remove([v.index])
            chest.add([v.index], w.get('chest',0)+mv, 'REPLACE'); n+=1
print('backpack moved',n)
bpy.context.view_layer.objects.active=me; me.select_set(True)
bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
bpy.ops.object.vertex_group_smooth(group_select_mode='ALL', factor=0.5, repeat=reps, expand=0.0)
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4)
bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.wm.save_as_mainfile(filepath=out+'.blend')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=out+'.glb', export_format='GLB', export_skins=True, export_animations=False, export_yup=True)
