"""Bake selected production meshes into a portable, untextured model.

Run in Blender with one of the original production sets loaded. The release
contains the resulting studies so opening a study needs no production files.
Only geometry, object transforms and the camera projection cross the boundary.
"""
from pathlib import Path
import json
import math
import sys

import bpy
import numpy as np
from mathutils import Matrix

BASE = Path(__file__).resolve().parents[1]
BUILD = "https://github.com/krishnerkar/sagrada-familia"
SHOTS = json.loads((BASE / "work/qa/mirada/shots.json").read_text())
# Positive list. No character meshes, embedded media, links or materials.
COLLECTIONS = {
    "01   Absis", "01   Andreu", "01   Bartomeu", "01   Bernabé",
    "01   Felip", "01   Jaume el Major", "01   Jaume el Menor",
    "01   Judes Tadeu", "01   Mare de Déu", "01   Maties", "01   Pau",
    "01   Pere", "01   Simó", "01   Tomàs", "02   Baptisteri i capelles",
    "02   Camp i jardí", "02   Jesucrist", "02   Portal i frontó",
    "02   Portals", "03   Mateu", "03   Nàrtex", "04   Joan",
    "04   Portes i vitralls", "05   Marc", "05   Set dons i nou cors",
    "06   Lluc", "07   Cobertera", "09   Sagristies", "14   Tetramorf",
    "15   Vèrtexs i llibres", "16   Ales", "20   Creu",
    "21   Ceràmica i inscripcions", "33   Cistells i espigues",
    "04   Cobertes", "11   Terrats i cobertes", "01   Obrador",
}
COLLECTIONS.update({
    "01   Vitralls i trifori", "02   Voltes", "03   Bosc", "04   Altar",
    "05   Estructura", "07   Baldaquí", "01   Guix i cendres", "03   Voltes",
    "01   The foundation course", "02   Timber and hand tools",
    "01   El clot", "02   Set capelles", "03   Abans de tancar les voltes",
    "03   Abans de tancar les voltes.001", "06   Contenció i desguàs",
    "08   Entre les fustes", "09   Reblert", "03   Bastides", "03   Muntatge",
    "08   Grua i cistelles", "08   Grua i cistelles.001", "34   Estintolament",
    "10   Puntals i corones", "17   Estintolament", "Passeres penjades",
})
SKIP = (
    "Ofici", "Seguidor", "Roba", "Pollard", "Wool cap", "Chisel", "Watch",
    "Walk", "Tend", "Trot", "Stoop", "Guide", "Haul", "Ciprer", "Muntador ",
    "Treball de cisell", "Escoda", "Maceta de picapedrer",
)
CRANE = {
    " Lones i xarxes", " Replans", "20   Creu.001", "27   Eines i eslingues",
    "27   Eines i eslingues.001", "28   Muntadors a la coberta",
    "29   Arribada del braç frontal", "23   Grua central darrere de la Glòria",
    "23   Grua central darrere de la Glòria.001", " Corretges i accessos",
    " Corretges i accessos.001", "06   Passeres",
}
CAMERA_PROPERTIES = (
    "type", "lens", "sensor_fit", "sensor_width", "sensor_height",
    "shift_x", "shift_y", "clip_start", "clip_end", "ortho_scale",
)


def column(collection, key, dtype=np.int32, components=1):
    values = np.empty(len(collection) * components, dtype=dtype)
    collection.foreach_get(key, values)
    return values


def geometry(obj):
    mesh = obj.to_mesh()
    try:
        return (column(mesh.vertices, "co", np.float32, 3),
                column(mesh.loops, "vertex_index"),
                column(mesh.polygons, "loop_start"),
                column(mesh.polygons, "use_smooth", np.bool_))
    finally:
        obj.to_mesh_clear()


def capture(shot):
    scene = bpy.context.scene
    frame = float(shot["frame"])
    scene.frame_set(math.floor(frame), subframe=frame % 1)
    deps = bpy.context.evaluated_depsgraph_get()
    camera = scene.camera.evaluated_get(deps)
    projection = {k: getattr(camera.data, k) for k in CAMERA_PROPERTIES}
    view = (camera.name, camera.matrix_world.normalized().copy(), projection)
    allow = COLLECTIONS | (CRANE if shot["scene"] == "CreuX" else set())
    objects, meshes = [], {}
    for obj in scene.objects:
        if obj.type not in {"MESH", "CURVE", "SURFACE", "FONT"}:
            continue
        if obj.hide_render or not obj.visible_camera or obj.display_type == "BOUNDS":
            continue
        group = next((c.name for c in obj.users_collection if c.name in allow), None)
        if group is None or obj.name.startswith(SKIP):
            continue
        if group == "02   Camp i jardí" and not obj.name.startswith("Buttresses"):
            continue
        if group == "01   Obrador" and not obj.name.startswith(("Escoles", "Passeig")):
            continue
        evaluated = obj.evaluated_get(deps)
        if max(evaluated.dimensions) < .0001:
            continue
        transform = evaluated.matrix_world.copy()
        if abs(transform.determinant()) < 1e-12:
            continue
        shared = not obj.modifiers and not getattr(obj.data, "shape_keys", None)
        key = ("mesh", obj.data.name) if shared else ("object", obj.name)
        if key not in meshes:
            meshes[key] = geometry(evaluated)
        if len(meshes[key][2]):
            objects.append((group.strip(), obj.name, transform, key))
    if not objects:
        raise ValueError("No eligible meshes in this set")
    return view, objects, meshes


def rebuild_mesh(key, arrays):
    position, indices, starts, smooth = arrays
    mesh = bpy.data.meshes.new(key[1])
    mesh.vertices.add(len(position) // 3)
    mesh.vertices.foreach_set("co", position)
    mesh.loops.add(len(indices))
    mesh.loops.foreach_set("vertex_index", indices)
    mesh.polygons.add(len(starts))
    mesh.polygons.foreach_set("loop_start", starts)
    mesh.polygons.foreach_set("use_smooth", smooth)
    mesh.update(calc_edges=True)
    return mesh


def put_camera(scene, view):
    name, world, data = view
    camera = bpy.data.cameras.new(name)
    for key, value in data.items():
        setattr(camera, key, value)
    obj = bpy.data.objects.new(name, camera)
    obj.matrix_world = world
    scene.collection.objects.link(obj)
    camera.passepartout_alpha = .94
    return obj


def configure(scene, shot):
    scene.name = "Casa de Llum  /  " + shot["title"]
    scene["Source"] = BUILD
    scene["Credits"] = BUILD + "/blob/main/CREDITS.md"
    scene["Set"] = shot["scene"]
    scene["Animation frame"] = float(shot["frame"])
    scene["Film timecode"] = shot["time"]
    scene["Edit frame"] = int(shot["edit"])
    scene["Study"] = "Static evaluated geometry in metres. Materials, city and people omitted."
    scene.unit_settings.system = "METRIC"
    scene.render.resolution_x = 3840
    scene.render.resolution_y = 2160
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.frame_end = 1
    scene.timeline_markers.new(shot["time"] + "   /   " + shot["title"], frame=1)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type != "VIEW_3D":
                continue
            v = area.spaces.active
            v.camera = scene.camera
            v.clip_start, v.clip_end = .03, 5000
            view = v.region_3d
            view.view_location = (0, 0, 60) if shot["scene"] != "CreuX" else (0, 0, 167)
            view.view_distance = 210 if shot["scene"] != "CreuX" else 28
            view.view_rotation = scene.camera.matrix_world.to_quaternion()
            view.view_perspective = "CAMERA"
            view.view_camera_zoom = 19
            v.overlay.show_overlays = False
            v.shading.type = "SOLID"
            v.shading.light = "STUDIO"
            v.shading.color_type = "SINGLE"
            v.shading.single_color = (.78, .745, .685)
            v.shading.show_cavity = True
            v.shading.cavity_type = "BOTH"
            v.shading.cavity_ridge_factor = .55
            v.shading.cavity_valley_factor = 1.3
            v.shading.show_specular_highlight = False


def main():
    number, output = sys.argv[sys.argv.index("--") + 1:]
    target = Path(output).resolve()
    if target.exists():
        raise FileExistsError(target)
    if number.isdecimal():
        shot = next(s for s in SHOTS if s["idx"] == number)
    else:
        import csv
        frames = BASE / "work/frame-index.csv"
        with frames.open() as source:
            r = next(row for row in csv.DictReader(source) if row["Edit frame"] == number[1:])
        shot = dict(scene=r["Scene"], frame=r["Animation frame"], time=r["MM SS FF"],
                    title=r["Scene"], edit=r["Edit frame"])
    if Path(bpy.data.filepath).stem != shot["scene"]:
        raise ValueError("Load " + shot["scene"] + ".blend before running this script")
    view, objects, arrays = capture(shot)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    groups, meshes = {}, {}
    for group, name, world, key in objects:
        if group not in groups:
            groups[group] = bpy.data.collections.new(group)
            scene.collection.children.link(groups[group])
        if key not in meshes:
            meshes[key] = rebuild_mesh(key, arrays[key])
        obj = bpy.data.objects.new(name, meshes[key])
        groups[group].objects.link(obj)
        obj.matrix_world = world
    scene.camera = put_camera(scene, view)
    bpy.context.view_layer.update()
    configure(scene, shot)
    print("STUDY", number, len(objects), "objects", len(meshes), "meshes",
          sum(len(m.polygons) for m in meshes.values()), "unique faces", flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)


if __name__ == "__main__":
    main()
