"""Check the public breakdown of the two isolated Blender views."""

import json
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
    print(f"Verified {len(building['collections'])} architectural collections and "
          f"{len(crew['workers'])} workers. The recorded totals are consistent.")


if __name__ == '__main__':
    main()
