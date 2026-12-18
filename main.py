"""Fastest maze shortest-path solver (Python 3.13, stdlib only).

Reads one test file holding several grid mazes separated by a blank
line from the only file in /input (or stdin when run by hand) and
writes one answer per maze: the fewest 4-directional moves from S to
E, or -1 when E is unreachable.

Search is a bidirectional breadth-first search over a byte grid
padded with a wall border, so neighbour steps need no bounds checks
and can never wrap around an edge. Each step expands one whole
level of whichever frontier is currently smaller, which keeps the
visited area down when one end is boxed in or in a corridor. A
single signed distance list records both searches: positive values
are distances from S plus one, negative values are distances from
E plus one, negated. Expanding a level that steps onto a cell the
other search already reached gives a complete path, and the best
such meeting within that level is the shortest path: any path not
yet found must be longer than the two frontier depths combined,
and a meeting found in this level is at most one more than that.
The four neighbour steps are unrolled, since this loop is the
whole cost on large mazes.
"""

import os
import sys

WALL = 35  # ord('#')


def solve(maze):
    """Shortest S->E move count for one maze (bytes, LF-separated)."""
    rows = maze.split(b"\n")
    while rows and not rows[-1]:
        rows.pop()
    height = len(rows)
    width = len(rows[0])
    stride = width + 1  # row length plus its LF in the raw bytes

    s_pos = maze.find(b"S")
    e_pos = maze.find(b"E")
    s_row, s_col = divmod(s_pos, stride)
    e_row, e_col = divmod(e_pos, stride)

    # No walls at all: the Manhattan distance is the answer, and the
    # C-speed count that proves it is far cheaper than any search.
    if maze.count(b"#") == 0:
        return abs(s_row - e_row) + abs(s_col - e_col)

    # Padded grid: a wall border all round, so +-1 / +-padded_width
    # steps from any real cell stay inside the array and edge cells
    # behave exactly like cells next to a wall.
    padded_width = width + 2
    grid = bytearray(b"#" * ((height + 2) * padded_width))
    for i, row in enumerate(rows):
        start = (i + 1) * padded_width + 1
        grid[start:start + width] = row

    start = (s_row + 1) * padded_width + s_col + 1
    goal = (e_row + 1) * padded_width + e_col + 1

    dist = [0] * len(grid)
    dist[start] = 1   # distance 0 from S, stored +1
    dist[goal] = -1   # distance 0 from E, stored -(0 + 1)
    front_s = [start]
    front_e = [goal]
    depth_s = 0
    depth_e = 0
    step = padded_width

    while front_s and front_e:
        if len(front_s) <= len(front_e):
            # Expand one level from S. A meeting total is
            # depth_s + 1 step + the E-side distance, which the
            # signed store holds as -seen - 1: depth_s - seen.
            nxt = []
            append = nxt.append
            nd = depth_s + 2  # stored value one step further out
            best = -1
            for cell in front_s:
                nb = cell - 1
                seen = dist[nb]
                if seen < 0:
                    total = depth_s - seen
                    if best < 0 or total < best:
                        best = total
                elif seen == 0 and grid[nb] != WALL:
                    dist[nb] = nd
                    append(nb)
                nb = cell + 1
                seen = dist[nb]
                if seen < 0:
                    total = depth_s - seen
                    if best < 0 or total < best:
                        best = total
                elif seen == 0 and grid[nb] != WALL:
                    dist[nb] = nd
                    append(nb)
                nb = cell - step
                seen = dist[nb]
                if seen < 0:
                    total = depth_s - seen
                    if best < 0 or total < best:
                        best = total
                elif seen == 0 and grid[nb] != WALL:
                    dist[nb] = nd
                    append(nb)
                nb = cell + step
                seen = dist[nb]
                if seen < 0:
                    total = depth_s - seen
                    if best < 0 or total < best:
                        best = total
                elif seen == 0 and grid[nb] != WALL:
                    dist[nb] = nd
                    append(nb)
            if best >= 0:
                return best
            front_s = nxt
            depth_s += 1
        else:
            # Expand one level from E, mirrored signs. A meeting
            # total is depth_e + 1 step + the S-side distance,
            # held as seen - 1: depth_e + seen.
            nxt = []
            append = nxt.append
            nd = -(depth_e + 2)
            best = -1
            for cell in front_e:
                nb = cell - 1
                seen = dist[nb]
                if seen > 0:
                    total = depth_e + seen
                    if best < 0 or total < best:
                        best = total
                elif seen == 0 and grid[nb] != WALL:
                    dist[nb] = nd
                    append(nb)
                nb = cell + 1
                seen = dist[nb]
                if seen > 0:
                    total = depth_e + seen
                    if best < 0 or total < best:
                        best = total
                elif seen == 0 and grid[nb] != WALL:
                    dist[nb] = nd
                    append(nb)
                nb = cell - step
                seen = dist[nb]
                if seen > 0:
                    total = depth_e + seen
                    if best < 0 or total < best:
                        best = total
                elif seen == 0 and grid[nb] != WALL:
                    dist[nb] = nd
                    append(nb)
                nb = cell + step
                seen = dist[nb]
                if seen > 0:
                    total = depth_e + seen
                    if best < 0 or total < best:
                        best = total
                elif seen == 0 and grid[nb] != WALL:
                    dist[nb] = nd
                    append(nb)
            if best >= 0:
                return best
            front_e = nxt
            depth_e += 1

    return -1


def main():
    data = None
    out_path = None
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        out_path = os.path.join("/output", name[:-3] + ".out")
    else:
        data = sys.stdin.buffer.read()

    answers = []
    for maze in data.strip(b"\n").split(b"\n\n"):
        if maze.strip():
            answers.append(str(solve(maze)))
    text = "\n".join(answers) + "\n"

    if out_path is not None:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
