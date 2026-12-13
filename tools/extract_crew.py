"""Freeze the 15 riggers from the last lift as a self-contained Blender study.

The original CreuX set is required only for extraction. The published study
opens on its own. Names are matched against the per-object evidence so other
people or props cannot enter the file.
"""
import json
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Vector

ROOT = Path(__file__).resolve().parents[1]
RECORD = json.loads((ROOT / "evidence/geometry/counts.json").read_text())["crew"]
BUILD = "https://github.com/krishnerkar/sagrada-familia"


def capture():
    if Path(bpy.data.filepath).stem != RECORD["scene"]:
        raise ValueError("Open the original CreuX production set first")
    frame = RECORD["animation_frame"]
    bpy.context.scene.frame_set(int(frame), subframe=frame % 1)
    graph = bpy.context.evaluated_depsgraph_get()
    objects = {i.object.name: i.object for i in graph.object_instances
               if not i.is_instance and i.object.type == "MESH" and not i.object.hide_render
               and any(c.name.strip() == "Personal" for c in i.object.original.users_collection)}
    if objects.keys() != RECORD["parts"].keys():
        raise ValueError("Crew objects differ from the exposure record")
    parts = []
    for name, data in RECORD["parts"].items():
        body = name[name.index("Muntador "):]
        root = objects[body].matrix_world
        # Remove the staging on the tower. Keep scale, posture and equipment.
        local = Matrix.Rotation(-root.to_euler("XYZ").z, 4, "Z") @ Matrix.Translation(-root.translation)
        obj = objects[name]
        matrix = local @ obj.matrix_world
        mesh = obj.to_mesh()
        try:
            xyz = [matrix @ v.co for v in mesh.vertices]
            faces = [p.vertices[:] for p in mesh.polygons]
            smooth = [p.use_smooth for p in mesh.polygons]
            if (len(xyz), len(faces), len(mesh.loop_triangles)) != (
                    data["vertices"], data["faces"], data["triangles"]):
                raise ValueError("Mismatched geometry for " + name)
            parts.append((name, body, data["mesh"], xyz, faces, smooth))
        finally:
            obj.to_mesh_clear()
    return parts


def configure(scene):
    scene.name = "The last lift  /  Platform crew"
    scene["Source"] = BUILD + "/tree/main/evidence/geometry"
    scene["Credits"] = BUILD + "/blob/main/CREDITS.md"
    scene["Set"] = RECORD["scene"]
    scene["Animation frame"] = RECORD["animation_frame"]
    scene["Film timecode"] = RECORD["edit_time"]
    scene["Edit frame"] = RECORD["edit_frame"]
    scene["Study"] = "15 static poses. Each collection contains one worker and equipment."
    scene["Base"] = "Mint • Carpenter Character and six portrait meshes • CC0 1.0"
    scene["Motion"] = "Carnegie Mellon University Motion Capture Database • NSF EIA-0196217"
    scene.unit_settings.system = "METRIC"
    scene.render.fps = 24
    scene.render.filepath = "//"
    scene.frame_end = 1
    scene.render.engine = "BLENDER_WORKBENCH"
    for screen in bpy.data.screens:
        for area in screen.areas:
            view = area.spaces.active
            if view.type == "FILE_BROWSER" and view.params:
                view.params.directory = b"//"
            if view.type != "VIEW_3D":
                continue
            view.clip_start, view.clip_end = .001, 200
            region = view.region_3d
            region.view_perspective = "ORTHO"
            region.view_rotation = Vector((.07, -1, .65)).to_track_quat("Z", "Y")
            region.view_location = (0, 0, .87)
            region.view_distance = 7.7
            view.shading.type = "SOLID"
            view.shading.light = "STUDIO"
            view.shading.color_type = "SINGLE"
            view.shading.single_color = (.75, .735, .69)
            view.shading.show_cavity = True
            view.shading.cavity_type = "BOTH"
            view.overlay.show_stats = True
            view.overlay.show_floor = False
            view.overlay.show_axis_x = view.overlay.show_axis_y = False
            view.overlay.show_cursor = False
            view.overlay.wireframe_opacity = .45
            view.overlay.wireframe_threshold = 1.0


def main():
    output = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
    if output.exists():
        raise FileExistsError(output)
    parts = capture()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    configure(scene)
    groups = {}
    for name, body, source, xyz, faces, smooth in parts:
        if body not in groups:
            group = bpy.data.collections.new(body)
            scene.collection.children.link(group)
            groups[body] = (group, len(groups))
        group, i = groups[body]
        mesh = bpy.data.meshes.new(source)
        mesh.from_pydata(xyz, [], faces)
        mesh.polygons.foreach_set("use_smooth", smooth)
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        group.objects.link(obj)
        obj.location = ((i % 5 - 2) * 1.34, (i // 5 - 1) * 2.55, 0)
        if body.startswith("Muntador 02 "):
            obj.show_wire = obj.show_all_edges = True
            if name == body:
                bpy.context.view_layer.objects.active = obj
    bpy.context.view_layer.update()
    print("CREW", len(groups), "people,", len(parts), "meshes")
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)


if __name__ == "__main__":
    main()
