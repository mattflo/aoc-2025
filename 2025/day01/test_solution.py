import pytest
import re


class Dial:
    dial = range(0, 100)
    signs = {"R": 1, "L": -1}

    def __init__(self, start: int = 50):
        self.current = start
        self.stops = []
        self.num_zeros = 0

    def turn(self, turn: str) -> int:
        match = re.match(r"([RL])(\d+)", turn)
        direction = match.group(1)
        steps = int(match.group(2))
        sign = self.signs[direction]
        offset = sign * steps
        self.current = self.dial[(self.current + offset) % len(self.dial)]
        self.stops.append(self.current)
        if self.current == 0:
            self.num_zeros += 1
        return self.current


@pytest.fixture
def dial() -> Dial:
    return Dial()


def test_turn(dial: Dial):
    assert dial.turn("R0") == 50
    assert dial.turn("L0") == 50
    assert dial.turn("R1") == 51
    assert dial.turn("L1") == 50


def test_boundaries():
    dial = Dial(start=0)
    assert dial.turn("L1") == 99


def test_examples(dial: Dial):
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

    for turn, expected in turns:
        assert dial.turn(turn) == expected

    assert dial.stops == [82, 52, 0, 95, 55, 0, 99, 0, 14, 32]
    assert dial.num_zeros == 3


def test_aoc(dial: Dial):
    with open("input.txt") as f:
        for line in f:
            dial.turn(line.strip())
    print(len(dial.stops))
    print(dial.num_zeros)  # 1076
