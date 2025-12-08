from pprint import pprint
import pytest
from aocd import puzzle


def into_grid(data) -> dict[tuple[int, int], str]:
    grid: dict[tuple[int, int], str] = {}
    for y, line in enumerate(data.splitlines()):
        for x, char in enumerate(line):
            grid[x, y] = char if char != "S" else "|"
    return grid


def find(grid, char) -> list[tuple[int, int]]:
    matches = []
    for pos, value in grid.items():
        if value == char:
            matches.append(pos)
    return matches


def down_one(pos) -> tuple[int, int]:
    x, y = pos
    return x, y + 1


def up_one(pos) -> tuple[int, int]:
    x, y = pos
    return x, y - 1


def render(grid) -> dict[tuple[int, int], str]:
    max_x = max(x for x, _ in grid.keys())
    max_y = max(y for _, y in grid.keys())
    for y in range(max_y):
        print(f"{y:2d} ", end="")  # 0-based index at the beginning
        for x in range(max_x):
            print(grid[x, y], end="")
        print()


def split_direction(pos) -> list[tuple[int, int]]:
    "return one row down to the left and one row down to the right"
    x, y = pos
    return [(x - 1, y + 1), (x + 1, y + 1)]


def animate(
    grid: str,
    should_render: bool = False,
) -> dict[tuple[int, int], str]:
    grid = into_grid(grid)
    max_rows = max(y for _, y in grid.keys())
    dag = {}

    root_node = find(grid, "|")[0]
    done = False
    while not done:
        pos_of_interest = find(grid, "|")
        for pos in pos_of_interest:
            next_down_pos = down_one(pos)
            if next_down_pos[1] >= max_rows:
                done = True
                break
            next_down_char = grid.get(next_down_pos)
            if next_down_char is None:
                done = True
                break
            if next_down_char in [".", "|"]:
                grid[next_down_pos] = "|"
                dag[pos] = dag.get(pos, set()) | {next_down_pos}
            if next_down_char == "^":
                split_pos = split_direction(pos)
                for split_pos in split_pos:
                    dag[pos] = dag.get(pos, set()) | {split_pos}
                    grid[split_pos] = "|"

    if should_render:
        render(grid)

    total_splits = 0
    splitters = find(grid, "^")
    for splitter in splitters:
        one_above = up_one(splitter)
        one_above_char = grid.get(one_above)
        if one_above_char == "|":
            total_splits += 1

    return total_splits, grid, dag, root_node


def test_example():
    total_splits, _, _, _ = animate(puzzle.examples[0].input_data, should_render=True)
    assert total_splits == 21


def test_aoc_day07_part_a():
    total_splits, _, _, _ = animate(puzzle.input_data)
    puzzle.answer_a = total_splits
    assert total_splits == 1638


def count_paths_from_root(dag, root):
    memo = {}

    def count(node):
        if node in memo:
            return memo[node]

        children = dag.get(node, [])

        if not children:
            memo[node] = 1
            return 1

        total = sum(count(child) for child in children)
        memo[node] = total
        return total

    total = count(root)
    return total


def test_example_part_b():
    total_splits, grid, dag, root_node = animate(puzzle.examples[0].input_data)
    total_paths = count_paths_from_root(dag, root_node)
    assert total_paths == 40


def test_aoc_day07_part_b():
    _, _, dag, root_node = animate(puzzle.input_data)
    total_paths = count_paths_from_root(dag, root_node)
    puzzle.answer_b = total_paths
    assert total_paths == 7759107121385
