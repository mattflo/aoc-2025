from typing import Generator
import pytest
import re

signs = {"R": 1, "L": -1}
dial_size = 100


def get_ticks(current: list[int], turn: str) -> Generator[int, None, None]:
    match = re.match(r"([RL])(\d+)", turn)
    direction = match.group(1)
    steps = int(match.group(2))
    sign = signs[direction]
    last = current[-1] if current else 50
    for i in range(abs(steps)):
        yield (last + (i + 1) * sign) % dial_size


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


def test_examples():
    turns = [
        ("L68", 82),
        ("L30", 52),
        ("R48", 0),
        ("L5", 95),
        ("R60", 55),
        ("L55", 0),
        ("L1", 99),
        ("L99", 0),
        ("R14", 14),
        ("L82", 32),
    ]

    ticks = [50]

    for turn, expected in turns:
        ticks.extend(get_ticks(ticks, turn))
        assert ticks[-1] == expected

    assert ticks.count(0) == 6


def test_aoc_day01():
    ticks = [50]
    stops_at_zero = 0
    with open("input.txt") as f:
        for line in f:
            ticks.extend(get_ticks(ticks, line.strip()))
            if ticks[-1] == 0:
                stops_at_zero += 1
    # part 1
    assert stops_at_zero == 1076
    # part 2
    assert ticks.count(0) == 6379
