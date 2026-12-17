#!/usr/bin/env python3
"""Merge youtube + pinterest (if present) -> sources/index.json"""
import json, pathlib
items=[]
for name in ["sources/youtube_index.json","sources/pinterest_index.json"]:
    p=pathlib.Path(name)
    if p.exists(): items+=json.loads(p.read_text()).get("items",[])
# Pinterest boards list, if owner added one: one board URL per line
boards=pathlib.Path("sources/pinterest_boards.txt")
if boards.exists():
    for line in boards.read_text().splitlines():
        line=line.strip()
        if line and not line.startswith("#"):
            items.append({"source":"pinterest","eye":"pinterest-board-eye","id":line,
              "title":line.rstrip("/").split("/")[-1],"description":"","tags":[],
              "collection":"","url":line,"thumbnail":"","published":"","owner":"yetimonstersink"})
pathlib.Path("sources/index.json").write_text(json.dumps({"items":items},indent=2))
print(f"{len(items)} total -> sources/index.json")
