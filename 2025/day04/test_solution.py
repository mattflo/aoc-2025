from itertools import product
from typing import Generator
import pytest


@pytest.fixture
def aoc_day04_input():
    with open("input.txt", "r") as file:
        return file.read()


@pytest.fixture
def example_input():
    return """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""


def read_grid(input: str) -> dict[tuple[int, int], str]:
    return {
        (i, j): char
        for i, line in enumerate(input.split("\n"))
        for j, char in enumerate(line)
    }


def neighbor_coordinates(
    point: tuple[int, int],
) -> Generator[tuple[int, int], None, None]:
    i, j = point
    for di, dj in product([-1, 0, 1], repeat=2):
        if (di, dj) != (0, 0):
            yield (i + di, j + dj)


def test_neighbor_coordinates():
    assert list(neighbor_coordinates((0, 0))) == [
        (-1, -1),
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 1),
        (1, -1),
        (1, 0),
        (1, 1),
    ]


def accessible_rolls(grid: dict[tuple[int, int], str]) -> int:
    new_grid = {}
    accessible_rolls = 0
    for point, value in grid.items():
        if value == "@":
            new_grid[point] = value
            nearby_roll_count = sum(
                grid.get(nc) == "@" for nc in neighbor_coordinates(point)
            )
            if nearby_roll_count < 4:
                new_grid[point] = "."
                accessible_rolls += 1
    return accessible_rolls, new_grid


def test_example_input(example_input):
    grid = read_grid(example_input)
    accessible_count, _ = accessible_rolls(grid)
    assert accessible_count == 13


def test_aoc_day04_part1(aoc_day04_input):
    grid = read_grid(aoc_day04_input)
    accessible_count, _ = accessible_rolls(grid)
    assert accessible_count == 1533


def test_aoc_day04_part2(aoc_day04_input):
    grid = read_grid(aoc_day04_input)
    total_accessible_count = 0
    while True:
        accessible_count, new_grid = accessible_rolls(grid)
        if accessible_count == 0:
            break
        total_accessible_count += accessible_count
        grid = new_grid
    assert total_accessible_count == 9206
