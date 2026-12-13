"""Read-only Blender 4.5 test for public scene and edit packages."""
import json
from pathlib import Path

import bpy

data = bpy.data
scene = bpy.context.scene
name = Path(data.filepath)
assert not data.libraries
assert not any(text.use_module for text in data.texts)
if scene.sequence_editor and len(scene.sequence_editor.strips):
    strips = list(scene.sequence_editor.strips)
    movies = sorted((v for v in strips if v.type == "MOVIE"), key=lambda v: v.frame_final_start)
    sounds = [v for v in strips if v.type == "SOUND"]
    assert len(movies) == len(scene.timeline_markers) == 17
    assert len(sounds) == 2
    cursor = 1
    for movie in movies:
        assert movie.frame_final_start == cursor
        assert movie.filepath.startswith("//work/finish/Llevant/")
        assert Path(bpy.path.abspath(movie.filepath)).is_file(), movie.filepath
        cursor = movie.frame_final_end
    assert cursor == 2881
    for sound in sounds:
        assert sound.sound.filepath.startswith("//work/audio/printK/")
        assert Path(bpy.path.abspath(sound.sound.filepath)).is_file()
        assert sound.frame_final_duration == 2880
    print("EDIT OK", name.name, cursor - 1, "frames", len(strips), "strips")
elif scene.get("Set") == "CreuX" and scene.camera is None:
    record = Path(__file__).resolve().parents[1] / "evidence/geometry/counts.json"
    crew = json.loads(record.read_text())["crew"]
    assert scene["Edit frame"] == crew["edit_frame"]
    assert scene["Animation frame"] == crew["animation_frame"]
    assert scene["Film timecode"] == crew["edit_time"]
    assert len(data.scenes) == 1 and len(data.collections) == len(crew["workers"]) == 15
    assert len(data.meshes) == len(data.objects) == len(crew["parts"]) == 60
    assert not data.actions and not data.armatures and not data.shape_keys
    assert not data.texts and not data.sounds and not data.movieclips
    assert not [im for im in data.images if im.source == "FILE"]
    assert not data.materials and not data.node_groups
    assert not scene.animation_data
    assert not scene.sequence_editor or not scene.sequence_editor.strips
    assert not bpy.utils.blend_paths()
    assert set(scene.objects.keys()) == set(crew["parts"])
    for group in data.collections:
        assert len(group.objects) == 4 and group.name in group.objects
        for obj in group.objects:
            assert obj.type == "MESH" and obj.data.users == 1
            assert not obj.animation_data and not obj.modifiers and not obj.constraints
            assert not obj.data.animation_data and not obj.data.materials
            assert obj.name.endswith(group.name)
            expect = crew["parts"][obj.name]
            assert int(group.name.split()[1]) == expect["worker"]
            mesh = obj.data
            assert len(mesh.vertices) == expect["vertices"], obj.name
            assert len(mesh.polygons) == expect["faces"], obj.name
            assert len(mesh.loop_triangles) == expect["triangles"], obj.name
    print("CREW OK", name.name, len(data.collections), "workers,", len(data.meshes), "meshes,",
          sum(len(m.loop_triangles) for m in data.meshes), "triangles")
else:
    assert scene.camera and scene.camera.type == "CAMERA"
    assert len(data.meshes) > 0 and not data.texts
    assert not data.actions and not data.sounds and not data.movieclips
    assert not [im for im in data.images if im.source == "FILE"]
    assert not [o for o in scene.objects if o.type not in {"MESH", "CAMERA"}]
    assert not any(o.animation_data or o.modifiers for o in scene.objects)
    assert not any(m.materials for m in data.meshes)
    assert abs(scene.camera.matrix_world.determinant() - 1.0) < .001
    print("STUDY OK", name.name, scene["Edit frame"], len(data.objects) - 1,
          "objects", sum(len(m.polygons) for m in data.meshes), "faces")

