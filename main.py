#!/usr/bin/env python3
"""Entry: Fastest Python 3.13 maze shortest-path.

Reads mazes from the single file in /input/<id>.in and writes one answer
line per maze to /output/<id>.out: the number of moves on a shortest
path from S to E, or -1 if E is unreachable.
"""
import os
import sys
from collections import deque

VERSION = "1.0.0"


def solve_maze(grid):
    """Return shortest S->E move count for one grid, or -1 if unreachable.

    Breadth-first search guarantees the first time E is reached is the
    shortest; a bytearray visited map keeps it fast for the timed judge.
    """
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    start = end = None
    for r in range(rows):
        row = grid[r]
        c = row.find("S")
        if c >= 0:
            start = (r, c)
        c = row.find("E")
        if c >= 0:
            end = (r, c)
    if start is None or end is None:
        return -1
    if start == end:
        return 0

    seen = bytearray(rows * cols)
    sr, sc = start
    seen[sr * cols + sc] = 1
    queue = deque([(sr, sc, 0)])
    while queue:
        r, c, d = queue.popleft()
        nd = d + 1
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
                idx = nr * cols + nc
                if not seen[idx]:
                    if nr == end[0] and nc == end[1]:
                        return nd
                    seen[idx] = 1
                    queue.append((nr, nc, nd))
    return -1


def read_mazes(path):
    """Yield each maze as a list of strings, split by blank separator lines."""
    with open(path, "r", encoding="utf-8") as handle:
        lines = handle.read().split("\n")
    grid = []
    for line in lines:
        if line == "":
            if grid:
                yield grid
                grid = []
        else:
            grid.append(line)
    if grid:
        yield grid


def main():
    in_dir = "/input"
    out_dir = "/output"
    files = [f for f in os.listdir(in_dir) if not f.startswith(".")]
    if not files:
        return
    in_path = os.path.join(in_dir, files[0])
    answers = [str(solve_maze(g)) for g in read_mazes(in_path)]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, files[0].replace(".in", ".out"))
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
