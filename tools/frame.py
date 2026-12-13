#!/usr/bin/env python3
"""Look up a frame or audit the published cut. Uses the Python standard library."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "work"
FPS = 24


def index():
    with (WORK / "frame-index.csv").open(encoding="utf8", newline="") as source:
        return list(csv.DictReader(source))


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def tc(n):
    """Map a one-based edit number to zero-based minutes, seconds, frames."""
    seconds, ff = divmod(n - 1, FPS)
    mm, ss = divmod(seconds, 60)
    return f"{mm:02d}:{ss:02d}:{ff:02d}"


def number(text):
    if text.isdecimal():
        return int(text)
    fields = text.split(":")
    if len(fields) not in (2, 3) or not all(part.isdecimal() for part in fields):
        raise ValueError("Use a one-based frame number, MM:SS or MM:SS:FF")
    mm, ss, ff = [int(part) for part in fields] + [0] * (3 - len(fields))
    if ss >= 60 or ff >= FPS:
        raise ValueError("Seconds must be below 60 and frames below 24")
    return (mm * 60 + ss) * FPS + ff + 1


def receipt_path(row):
    return WORK / "render" / row["Film roll"] / "frames.jsonl"


def receipts(rows):
    reports = defaultdict(list)
    for path in sorted({receipt_path(r) for r in rows}):
        with path.open(encoding="utf8") as stream:
            for line, text in enumerate(stream, 1):
                if text.strip():
                    rec = json.loads(text)
                    reports[path.parent.name, rec["frame"]].append((line, rec))
    return reports


def match(row, reports):
    for line, rec in reports[row["Film roll"], int(row["Roll frame"])]:
        if (rec["input"] == row["Scene"] + ".blend"
                and abs(rec["time"] - float(row["Animation frame"])) < .001
                and rec["dimensions"] == [3840, 2160]
                and rec["cap"] == int(row["Sample limit"])):
            return line, rec
    raise ValueError(f"No matching principal exposure for {row['MM SS FF']}")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(rows):
    cues = read(WORK / "finish/cuesJ.json")
    shots = read(WORK / "qa/mirada/shots.json")
    require(len(rows) == 2880 and len(cues) == 17, "Unexpected film length")
    reports = receipts(rows)
    cursor = 1
    distinct = set()
    for cue in cues:
        key = cue["key"]
        require(cue["start"] == cursor, "Cut gap at " + key)
        grade = read(WORK / "finish/Llevant" / (key + ".json"))
        require(int(grade["nb_read_frames"]) == cue["count"], "Strip length mismatch " + key)
        for offset in range(cue["count"]):
            row = rows[cursor - 1]
            require(row["MM SS FF"] == tc(cursor) and int(row["Edit frame"]) == cursor,
                    f"Bad timecode at {cursor}")
            require(row["Sequence"] == key and int(row["Sequence frame"]) == offset + 1,
                    f"Bad cut at {cursor}")
            require(row["Scene"] in cue["scenes"], f"Unexpected set at {cursor}")
            match(row, reports)
            distinct.add((row["Film roll"], row["Roll frame"]))
            cursor += 1
    require(cursor == len(rows) + 1, "Missing film tail")
    require(len(distinct) == len(rows), "Duplicate principal roll addresses")
    require(len(shots) == 12, "Expected twelve comparison pairs")
    for shot in shots:
        row = rows[int(shot["edit"]) - 1]
        require(shot["time"] == row["MM SS FF"] and shot["scene"] == row["Scene"]
                and float(shot["frame"]) == float(row["Animation frame"]),
                "Wrong comparison " + shot["idx"])
        camera = read(WORK / "qa/mirada" / (shot["key"] + "-cam.json"))
        require(camera["shot"] == row, "Viewport metadata mismatch " + shot["idx"])
    print(f"Verified {len(cues)} cuts, {len(rows):,} principal exposures and "
          f"{len(shots)} camera comparisons.")
    print(f"{sum(bool(r['Other exposure']) for r in rows)} frames also have a secondary source.")
    print("Checked the edit records and render logs. Media files have separate SHA-256 manifests.")


def inspect(row):
    line, rec = match(row, receipts([row]))
    print(f"{row['MM SS FF']}  ·  edit {row['Edit frame']}  ·  {row['Calendar']}")
    print(f"Set       {rec['input']}  at {row['Animation frame']}")
    print(f"Camera    {rec['camera']}")
    print(f"Sequence  {row['Sequence']} / {row['Sequence frame']}")
    print(f"Roll      {row['Film roll']} / {row['Roll frame']}")
    print(f"Exposure  {rec['dimensions'][0]} × {rec['dimensions'][1]}  ·  "
          f"shutter {row['Shutter']}  ·  sample cap {rec['cap']}")
    if row["Other exposure"]:
        print("Also      " + row["Other exposure"])
    print(f"Record    {receipt_path(row).relative_to(ROOT)}:{line}")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    choice = cli.add_mutually_exclusive_group(required=True)
    choice.add_argument("frame", nargs="?", help="Edit frame, MM:SS, or MM:SS:FF")
    choice.add_argument("--verify", action="store_true", help="Check every principal exposure")
    args = cli.parse_args()
    try:
        rows = index()
        if args.verify:
            verify(rows)
        else:
            n = number(args.frame)
            require(1 <= n <= len(rows), "The edit spans 1–2880 (00:00:00 to 01:59:23)")
            inspect(rows[n - 1])
    except (OSError, ValueError, KeyError, IndexError) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
