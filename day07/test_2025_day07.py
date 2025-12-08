import pytest
from aocd import puzzle
from functools import cache
from collections import defaultdict


type Coord = tuple[int, int]
type Grid = dict[Coord, str]


def into_grid(data: str) -> Grid:
    return {
        (x, y): char if char != "S" else "|"
        for y, line in enumerate(data.splitlines())
        for x, char in enumerate(line)
    }


def find(grid: Grid, char: str) -> list[Coord]:
    return [pos for pos, value in grid.items() if value == char]


def down_one(pos: Coord) -> Coord:
    x, y = pos
    return x, y + 1


def up_one(pos: Coord) -> Coord:
    x, y = pos
    return x, y - 1


def render(grid: Grid) -> None:
    max_x = max(x for x, _ in grid.keys())
    max_y = max(y for _, y in grid.keys())
    for y in range(max_y):
        print(f"{y:2d} ", end="")
        for x in range(max_x):
            print(grid[x, y], end="")
        print()


def split_direction(pos: Coord) -> list[Coord]:
    "return one row down to the left and one row down to the right"
    x, y = pos
    return [(x - 1, y + 1), (x + 1, y + 1)]


def iterate(grid: Grid, dag: dict[Coord, set[Coord]], max_rows: int) -> None:
    while True:
        for pos in find(grid, "|"):
            next_down_pos = down_one(pos)
            if next_down_pos[1] >= max_rows:
                return
            match grid.get(next_down_pos):
                case "." | "|":
                    grid[next_down_pos] = "|"
                    dag[pos].add(next_down_pos)
                case "^":
                    for split_pos in split_direction(pos):
                        dag[pos].add(split_pos)
                        grid[split_pos] = "|"


def animate(
    grid: str,
) -> tuple[int, Grid, dict[Coord, set[Coord]], Coord]:
    grid = into_grid(grid)
    max_rows = max(y for _, y in grid.keys())
    dag = defaultdict(set)
    root_node = find(grid, "|")[0]

    iterate(grid, dag, max_rows)

    total_splits = 0
    splitters = find(grid, "^")
    for splitter in splitters:
        one_above = up_one(splitter)
        one_above_char = grid.get(one_above)
        if one_above_char == "|":
            total_splits += 1

    return total_splits, grid, dag, root_node


def test_example():
    total_splits, _, _, _ = animate(puzzle.examples[0].input_data)
    assert total_splits == 21


def test_aoc_day07_part_a():
    total_splits, _, _, _ = animate(puzzle.input_data)
    puzzle.answer_a = total_splits
    assert total_splits == 1638


def count_paths_from_root(dag: dict[Coord, set[Coord]], root: Coord) -> int:
    @cache
    def count(node):
        children = dag.get(node, ())
        return sum(count(child) for child in children) if children else 1

    return count(root)


def test_example_part_b():
    _, _, dag, root_node = animate(puzzle.examples[0].input_data)
    total_paths = count_paths_from_root(dag, root_node)
    assert total_paths == 40


def test_aoc_day07_part_b():
    _, _, dag, root_node = animate(puzzle.input_data)
    total_paths = count_paths_from_root(dag, root_node)
    puzzle.answer_b = total_paths
    assert total_paths == 7759107121385
