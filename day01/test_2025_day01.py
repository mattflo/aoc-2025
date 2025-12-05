from typing import Generator
from aocd import puzzle
import pytest
import re

signs = {"R": 1, "L": -1}
dial_size = 100


@pytest.fixture
def expected_intermediate_stops():
    return [
        82,
        52,
        0,
        95,
        55,
        0,
        99,
        0,
        14,
        32,
    ]


def get_ticks(current: list[int], turn: str) -> Generator[int, None, None]:
    match = re.match(r"([RL])(\d+)", turn)
    direction = match.group(1)
    steps = int(match.group(2))
    sign = signs[direction]
    last = current[-1] if current else 50
    for i in range(abs(steps)):
        yield (last + (i + 1) * sign) % dial_size


def test_examples(expected_intermediate_stops: list[int]):
    inputs = puzzle.examples[0].input_data.split("\n")
    turns = zip(inputs, expected_intermediate_stops)

    ticks = [50]

    for turn, expected in turns:
        ticks.extend(get_ticks(ticks, turn))
        assert ticks[-1] == expected

    assert ticks.count(0) == 6


def test_get_ticks():
    ticks = [50]
    ticks.extend(get_ticks(ticks, "R1"))
    assert ticks == [50, 51]

    *_, last = get_ticks([50], "R50")
    assert last == 0

    *_, last = get_ticks([50], "L50")
    assert last == 0

    *_, last = get_ticks([0], "L1")
    assert last == 99

    ticks = [50]
    ticks.extend(get_ticks(ticks, "R150"))
    assert ticks[-1] == 0
    assert ticks.count(0) == 2


def test_aoc_day01():
    ticks = [50]
    stops_at_zero = 0
    for line in puzzle.input_data.split("\n"):
        ticks.extend(get_ticks(ticks, line.strip()))
        if ticks[-1] == 0:
            stops_at_zero += 1

    puzzle.answer_a = stops_at_zero
    assert stops_at_zero == 1076

    puzzle.answer_b = ticks.count(0)
    assert ticks.count(0) == 6379
