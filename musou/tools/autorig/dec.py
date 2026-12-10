import bpy,sys
a=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.ply_import(filepath=a[0])
o=bpy.context.selected_objects[0]; bpy.context.view_layer.objects.active=o
md=o.modifiers.new('d','DECIMATE'); md.ratio=float(a[2]); bpy.ops.object.modifier_apply(modifier='d')
bpy.ops.object.shade_smooth()
print('tris',sum(len(p.vertices)-2 for p in o.data.polygons))
bpy.ops.wm.ply_export(filepath=a[1], export_selected_objects=True, export_normals=False, export_uv=False, export_colors='NONE')
