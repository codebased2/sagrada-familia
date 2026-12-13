"""Read-only Blender 4.5 test for public scene and edit packages."""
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

