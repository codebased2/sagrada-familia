"""Check the public breakdown of the two isolated Blender views."""

import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'evidence/geometry/counts.json'
METRICS = ('vertices', 'faces', 'triangles')


def check_total(rows, target, columns=METRICS):
    rows = list(rows)
    for key in columns:
        actual = sum(row[key] for row in rows)
        if actual != target[key]:
            raise ValueError(f"{key} total is {actual}, expected {target[key]}")


def check_model(crew, number):
    """Compare each public glTF part to its Blender mesh without needing Blender."""
    data = (ROOT / "docs/assets" / f"worker-{number}.glb").read_bytes()
    magic, version, size, length, kind = struct.unpack_from("<4sIII4s", data)
    if (magic, version, size, kind) != (b"glTF", 2, len(data), b"JSON"):
        raise ValueError("Invalid glTF header")
    doc = json.loads(data[20:20+length])
    binary, kind = struct.unpack_from("<I4s", data, 20+length)
    if kind != b"BIN\0" or len(data) != 28 + length + binary or doc["buffers"] != [{"byteLength": binary}]:
        raise ValueError("Invalid geometry payload")
    if doc["extras"]["worker"] != number or doc["extras"]["editFrame"] != crew["edit_frame"]:
        raise ValueError("Unexpected worker or exposure")
    mapping = {"Muntador": "Body", "Retrat": "Head", "Protecció": "Hard hat", "Cinta": "Lanyard"}
    parts = {mapping[k.split()[0]]: v for k, v in crew["parts"].items() if v["worker"] == int(number)}
    if len(doc["meshes"]) != 4 or set(parts) != {m["name"] for m in doc["meshes"]}:
        raise ValueError("Unexpected mesh selection")
    for mesh in doc["meshes"]:
        primitive, = mesh["primitives"]
        xyz = doc["accessors"][primitive["attributes"]["POSITION"]]
        tris = doc["accessors"][primitive["indices"]]
        lines = doc["accessors"][primitive["extras"]["edgeAccessor"]]
        expected = parts[mesh["name"]]
        if (xyz["count"] != expected["vertices"] or tris["count"] != expected["triangles"] * 3 or
                primitive["extras"]["faces"] != expected["faces"]):
            raise ValueError(f"Geometry mismatch for worker {number}, {mesh['name']}")
        for accessor, stride in [(tris, 3), (lines, 2)]:
            view = doc["bufferViews"][accessor["bufferView"]]
            if (accessor["componentType"] != 5123 or accessor["count"] % stride or
                    view["byteLength"] != 2 * accessor["count"]):
                raise ValueError("Invalid index data")
            start = 28 + length + view["byteOffset"]
            indices = struct.unpack_from(f"<{accessor['count']}H", data, start)
            if max(indices) >= xyz["count"]:
                raise ValueError("Indices outside the mesh")


def main():
    report = json.loads(SOURCE.read_text(encoding='utf8'))
    shots = json.loads((ROOT/'work/qa/mirada/shots.json').read_text(encoding='utf8'))
    building, crew = report['basilica'], report['crew']
    for group in (building, crew):
        match, = [s for s in shots if int(s['edit']) == group['edit_frame']]
        if (match['scene'], match['time'], float(match['frame'])) != (
                group['scene'], group['edit_time'], group['animation_frame']):
            raise ValueError("Incorrect exposure")
    check_total(building['collections'].values(), building, METRICS + ('objects',))
    check_total(crew['workers'].values(), crew)
    check_total(crew['parts'].values(), crew)
    for key, worker in crew['workers'].items():
        parts = [p for p in crew['parts'].values() if str(p['worker']) == key]
        if len(parts) != 4:
            raise ValueError(f"Unexpected mesh count for worker {key}")
        check_total(parts, worker)
    for number in ("01", "02", "18"):
        check_model(crew, number)
    print(f"Verified {len(building['collections'])} architectural collections and "
          f"{len(crew['workers'])} workers, including three browser models.")


if __name__ == '__main__':
    main()
