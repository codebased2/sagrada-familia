"""Export the three pictured workers for the browser from the public Blender file.

Blender 4.5 LTS • run with The_last_lift_crew.blend loaded. Geometry is in
metres, converted from Blender Z-up to glTF Y-up. No decimation or remeshing.
The original polygon edges are kept separately from the display triangles.
"""
import json
from pathlib import Path
import struct
import sys

import bpy
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CREW = json.loads((ROOT / "evidence/geometry/counts.json").read_text())["crew"]
TARGET = ROOT / "docs/assets"
LABELS = {"Muntador": "Body", "Retrat": "Head", "Protecció": "Hard hat", "Cinta": "Lanyard"}


def column(source, field, count, dtype):
    out = np.empty((len(source), count), dtype=dtype)
    source.foreach_get(field, out.ravel())
    return out


def upright(array):
    return np.column_stack((array[:, 0], array[:, 2], -array[:, 1]))


def export(number):
    root = next(c for c in bpy.data.collections if c.name.startswith(f"Muntador {number} "))
    nodes, meshes, views, accessors, buffer = [], [], [], [], bytearray()

    def add(array, target, name):
        buffer.extend(b"\0" * (-len(buffer) % 4))
        views.append(dict(buffer=0, byteOffset=len(buffer), byteLength=array.nbytes,
                          target=target, name=name))
        buffer.extend(array.tobytes())
        indices = target == 34963
        accessor = dict(bufferView=len(views) - 1, count=array.size if indices else len(array),
                        componentType=5123 if indices else 5126, type="SCALAR" if indices else "VEC3")
        if name == "Position":
            accessor.update(min=array.min(axis=0).tolist(), max=array.max(axis=0).tolist())
        accessors.append(accessor)
        return len(accessors) - 1

    for obj in sorted(root.objects, key=lambda x: x.name):
        part = CREW["parts"][obj.name]
        me = obj.data
        assert part["worker"] == int(number) and len(me.vertices) < 65536
        assert part["vertices"] == len(me.vertices)
        assert part["faces"] == len(me.polygons)
        assert part["triangles"] == len(me.loop_triangles)
        xyz = upright(column(me.vertices, "co", 3, "<f4"))
        normal = upright(column(me.vertices, "normal", 3, "<f4"))
        normal[np.linalg.norm(normal, axis=1) < 1e-5] = (0, 1, 0)
        normal /= np.linalg.norm(normal, axis=1, keepdims=True)
        triangles = column(me.loop_triangles, "vertices", 3, "<i4").astype("<u2")
        edges = column(me.edges, "vertices", 2, "<i4").astype("<u2")
        attributes = dict(POSITION=add(xyz, 34962, "Position"), NORMAL=add(normal, 34962, "Normal"))
        primitive = dict(attributes=attributes, indices=add(triangles, 34963, "Triangles"),
                         extras=dict(edgeAccessor=add(edges, 34963, "Polygon edges"),
                                     faces=len(me.polygons)))
        name = LABELS[obj.name.split()[0]]
        nodes.append(dict(name=name, mesh=len(meshes)))
        meshes.append(dict(name=name, primitives=[primitive]))
    assert len(meshes) == 4
    buffer.extend(b"\0" * (-len(buffer) % 4))
    doc = dict(asset=dict(version="2.0", generator="Casa de Llum • tools/pack_workers.py"),
               scene=0, scenes=[dict(name=root.name, nodes=list(range(len(nodes))))],
               nodes=nodes, meshes=meshes, buffers=[dict(byteLength=len(buffer))],
               bufferViews=views, accessors=accessors,
               extras=dict(worker=number, editFrame=CREW["edit_frame"],
                           source="https://github.com/krishnerkar/sagrada-familia/tree/main/evidence/geometry",
                           **CREW["workers"][str(int(number))]))
    header = json.dumps(doc, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    header += b" " * (-len(header) % 4)
    return (struct.pack("<4sII", b"glTF", 2, 28 + len(header) + len(buffer))
            + struct.pack("<I4s", len(header), b"JSON") + header
            + struct.pack("<I4s", len(buffer), b"BIN\0") + buffer)


if __name__ == "__main__":
    assert bpy.context.scene["Edit frame"] == CREW["edit_frame"] and len(bpy.data.objects) == 60
    for worker in ("01", "02", "18"):
        glb = export(worker)
        output = TARGET / f"worker-{worker}.glb"
        if "--check" in sys.argv:
            if output.read_bytes() != glb:
                raise ValueError(f"Mismatch in {output.name}")
        else:
            output.write_bytes(glb)
        print(output.name, len(glb), "bytes")
