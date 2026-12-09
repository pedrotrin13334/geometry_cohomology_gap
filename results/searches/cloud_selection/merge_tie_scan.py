#!/usr/bin/env python3
"""Merge the completed part of a scan with its sharded remainder.

Usage: merge_tie_scan.py original.out shard1.out shard2.out ... > merged.out

From the original file only the ROW lines of groups that reached a DIST
line (that is, finished groups) are kept. All ROW lines of the shard
files are added. GROUP and DIST lines are carried along for the record.
"""
import sys

def main():
    orig = sys.argv[1]
    shards = sys.argv[2:]
    completed = set()
    for line in open(orig, errors="replace"):
        if line.startswith("DIST "):
            completed.add(int(line.split()[1]))
    out = []
    seen = set()

    def add_row(line):
        parts = line.split()
        key = (int(parts[1]), int(parts[2]))
        if key not in seen:
            seen.add(key)
            out.append(line)

    for line in open(orig, errors="replace"):
        if line.startswith("ROW "):
            if int(line.split()[1]) in completed:
                add_row(line)
        elif line.startswith("GROUP ") or line.startswith("DIST "):
            out.append(line)
    for f in shards:
        for line in open(f, errors="replace"):
            if line.startswith("ROW "):
                add_row(line)
            elif line.startswith("GROUP ") or line.startswith("DIST "):
                out.append(line)
    sys.stdout.writelines(out)

if __name__ == "__main__":
    main()
