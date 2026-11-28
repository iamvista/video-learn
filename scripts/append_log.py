#!/usr/bin/env python3
"""Append one entry to the local learning log (a Markdown file), skipping duplicates.

Usage:
    python3 append_log.py <entry.md> --marker <unique string, e.g. the video URL>

The log path is $VIDEO_LEARN_HOME/LEARNING-LOG.md (default ~/video-learn/).
If the marker already appears in the log, nothing is written. After writing,
the file is read back and the marker must be present, otherwise exit code 1.
Local file only: nothing is sent anywhere.
"""
import os
import pathlib
import sys

HEADER = "# Learning log\n\nOne entry per video processed by video-learn.\n"


def log_path():
    base = pathlib.Path(os.environ.get("VIDEO_LEARN_HOME", "~/video-learn")).expanduser()
    return base / "LEARNING-LOG.md"


def append(entry_text, marker, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    current = path.read_text() if path.exists() else HEADER
    if marker in current:
        return "skipped"
    path.write_text(current.rstrip("\n") + "\n\n" + entry_text.strip("\n") + "\n")
    if marker not in path.read_text():
        return "failed"
    return "ok"


def main(argv):
    if len(argv) != 3 or argv[1] != "--marker":
        print(__doc__, file=sys.stderr)
        return 2
    entry = pathlib.Path(argv[0]).read_text()
    marker = argv[2]
    if marker not in entry:
        print("FAIL: the marker must appear in the entry itself", file=sys.stderr)
        return 1
    path = log_path()
    status = append(entry, marker, path)
    print({"ok": "OK", "skipped": "SKIPPED (already logged)", "failed": "FAIL"}[status], path)
    return 1 if status == "failed" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
