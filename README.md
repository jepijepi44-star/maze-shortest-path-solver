# Fastest Python 3.13 Maze Shortest-Path Solver

![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/jepijepi44-star/maze-shortest-path-solver/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/jepijepi44-star/maze-shortest-path-solver/reward.svg)

Entry for the make.fun bounty
[Fastest Python 3.13 Maze Shortest-Path Solver](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

`main.py` (Python 3.13, standard library only) reads a test file of
grid mazes separated by a blank line from the only file in `/input/`
and writes one answer per maze to the matching file in `/output/`:
the fewest 4-directional moves from `S` to `E`, or `-1` when `E`
cannot be reached. Run by hand with no `/input` file, it reads the
mazes from stdin and writes the answers to stdout instead.

## Approach

A bidirectional breadth-first search over a byte grid padded with a
wall border, so neighbour steps need no bounds checks and can never
wrap around an edge. Each step expands one whole level of whichever
frontier is currently smaller, keeping the visited area down when
one end is boxed in or inside a corridor. One signed distance list
records both searches (positive from `S`, negative from `E`), and
the best meeting found while expanding a level is the shortest
path. A maze with no walls at all is answered directly with the
Manhattan distance. The output is deterministic.

## License

MIT — see [LICENSE](LICENSE).
