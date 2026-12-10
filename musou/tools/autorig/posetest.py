import bpy, sys, math, mathutils
a=sys.argv[sys.argv.index('--')+1:]; blend,out=a
bpy.ops.wm.open_mainfile(filepath=blend)
sc=bpy.context.scene; ao=bpy.data.objects['rig']; me=bpy.data.objects['surgeon']
mat=bpy.data.materials.new('clay'); mat.use_nodes=True; mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.7,0.7,0.72,1)
me.data.materials.clear(); me.data.materials.append(mat)
# weight color view: second render with vertex color by top bone
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=12; sc.cycles.use_denoising=False
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0.35
sc.render.resolution_x=450; sc.render.resolution_y=700
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=2.1
co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
L=bpy.data.lights.new('s','SUN'); L.energy=4; lo=bpy.data.objects.new('s',L); sc.collection.objects.link(lo)
P=ao.pose.bones
for b in P: b.rotation_mode='XYZ'
def pose(spec):
    for b in P: b.rotation_euler=(0,0,0)
    for k,(x,y,z) in spec.items(): P[k].rotation_euler=(math.radians(x),math.radians(y),math.radians(z))
    bpy.context.view_layer.update()
poses={'armsup':{'upperArmR':(0,0,-70),'upperArmL':(0,0,70),'foreArmR':(40,0,0),'foreArmL':(40,0,0)},
       'kick':{'thighR':(-80,0,0),'shinR':(70,0,0),'thighL':(20,0,0),'chest':(0,25,0)},
       'swing':{'upperArmR':(-90,0,0),'foreArmR':(-30,0,0),'upperArmL':(60,0,0),'chest':(0,-30,0),'spine':(10,0,0)}}
for nm,sp in poses.items():
    pose(sp)
    for vn,ang in [('f',0),('s',90)]:
        t=math.radians(ang); d=mathutils.Vector((math.sin(t),-math.cos(t),0))*6
        co.location=mathutils.Vector((0,0,0.9))+d; co.rotation_euler=(math.radians(90),0,t)
        lo.rotation_euler=(math.radians(55),0,t+math.radians(25))
        sc.render.filepath=f'{out}_{nm}_{vn}.png'; bpy.ops.render.render(write_still=True)
