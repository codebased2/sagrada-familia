#!/usr/bin/env python3
"""Build the film website’s lookup tables from the published production records.

Use the standard library so the viewer can be checked from a fresh clone.
Re-running this script requires neither Blender nor the source plates.
"""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from frame import ROOT, WORK, index, match, read, receipts, require, verify

ASSETS = ROOT / "docs/assets"
SHOTS = WORK / "qa/mirada"
SURVEY = ROOT / "outputs/Research/Survey/Sagrada_Familia_20220601_aligned.ply"


def asset(path):
    file = ASSETS / path
    require(file.is_file() and file.stat().st_size > 0, f"Missing {file}")


def archive():
    records = read(SHOTS / "research.json")
    slots = read(SHOTS / "open.json")["rect"]
    selected = []
    for slot in slots:
        rec = records[slot["i"]]
        key = rec["id"]
        source = urlsplit(rec["source_url"])
        require(rec["open"] and rec["id"] == slot["id"] and
                re.match(r"^(Public domain|CC0)", rec["license"], re.I), key)
        require(source.scheme == "https" and source.hostname in {
            "commons.wikimedia.org", "cartotecadigital.icgc.cat", "mdc.csuc.cat",
            "www.nationaalarchief.nl"
        }, rec["id"])
        for suffix in ["", "-small"]:
            asset(f"records/{key}{suffix}.webp")
        selected.append({field: rec[field] for field in [
            "id", "year", "title", "author", "license", "source_url", "notes"
        ]})
    require(len(set(item["id"] for item in selected)) == 132 == len(selected),
            "The plates and the public selection differ")
    return selected


def catalog():
    rows = index()
    verify(rows)
    records = receipts(rows)
    cuts = read(ROOT / "evidence/sequences.json")
    studies = read(ROOT / "blender/studies.json")
    shots = read(SHOTS / "shots.json")
    for study in studies:
        n = study["frame"]
        require(rows[n-1]["Scene"] == study["scene"] and
                rows[n-1]["Sequence"] == study["key"] and
                rows[n-1]["MM SS FF"] == study["time"], study["file"])
    for shot in shots:
        key = shot["idx"]
        study, = [s for s in studies if s["pair"] == key]
        require(study["frame"] == int(shot["edit"]), key)
        for suffix in ["-film.jpg", "-thumb.webp", "-viewport.webp", "-clay.webp"]:
            asset(key + suffix)
    for cut in cuts:
        asset(f'cut-{cut["key"]}.jpg')
        require((WORK / "src" / (cut["source"] + ".py")).exists(), cut["key"])
        require(rows[cut["start"]-1]["MM SS FF"] == cut["tc"], cut["title"])
        require(rows[cut["start"]+cut["count"]-2]["Sequence"] == cut["key"], cut["key"])
    for name in ["screening.mp4", "cover.jpg", "night.jpg", "night-mobile.webp",
                 "crew.webp", "basilica.webp", "worker.webp",
                 "worker-01.glb", "worker-02.glb", "worker-18.glb",
                 *(f"plate-{i:02d}.webp" for i in range(1, 5))]:
        asset(name)
    # The line number is the one-based line of the actual exposure, including
    # intervening re-takes. The cut frame alone need not be the roll frame.
    fields = ["year", "roll", "take", "set", "time", "shutter", "limit", "other", "line"]
    frames = []
    for row in rows:
        line, _ = match(row, records)
        frames.append([row["Calendar"], row["Film roll"], int(row["Roll frame"]),
                       row["Scene"], row["Animation frame"], row["Shutter"],
                       int(row["Sample limit"]), row["Other exposure"], line])
    pairs = [{k: s[k] for k in ("idx", "key", "title", "desc", "year", "camera", "tris")}
             for s in shots]
    return dict(cuts=cuts, studies=studies, pairs=pairs, fields=fields, frames=frames,
                records=archive())


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Check the existing assets without writing")
    args = cli.parse_args()
    data = catalog()
    js = ("// Generated from the production records by tools/build_viewer.py.\n"
          "const filmIndex = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    files = {
        ROOT / "docs/catalog.js": js.encode("utf8"),
        ASSETS / "survey.ply": SURVEY.read_bytes()
    }
    for file, contents in files.items():
        if args.check:
            require(file.read_bytes() == contents, f"Rebuild {file.name}")
        else:
            file.write_bytes(contents)
    print("Viewer ready with", len(data["records"]), "records and", len(data["studies"]),
          "camera studies. Survey matches the registered PLY.")


if __name__ == "__main__":
    main()
