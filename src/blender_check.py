import bpy, json, struct
from pathlib import Path
dest=Path(__file__).resolve().parents[1]/'output'/'Dunhua-1986.glb'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(dest))
scene=bpy.context.scene
meshes=[o for o in scene.objects if o.type=='MESH']
cameras=[o for o in scene.objects if o.type=='CAMERA']
print('Meshes and polygons',[(o.name,len(o.data.polygons)) for o in meshes])
print('Cameras',[o.name for o in cameras])
print('Textures',[(i.name,tuple(i.size)) for i in bpy.data.images])
assert len(cameras)==10
with dest.open("rb") as glb:
    glb.seek(12)
    header=json.loads(glb.read(struct.unpack("<II",glb.read(8))[0]))
assert header['extras']['year']==1986 and len(header['cameras'])==10
assert {c.name for c in cameras}=={n['name'] for n in header['cameras']}
assert all(len(m.data.uv_layers)>0 for m in meshes if m.name=='sign') and any(m.name=='sign' for m in meshes)
expected={m['name']:sum(header['accessors'][p['indices']]['count']//3 for p in m['primitives']) for m in header['meshes']}
assert {o.name:len(o.data.polygons) for o in meshes}==expected
assert sum(expected.values())==header['extras']['triangles']
assert any(tuple(i.size)==(4096,8192) for i in bpy.data.images)
print('Dunhua 1986 Blender import OK')
