import pytest


@pytest.fixture
def input_lines() -> list[str]:
    with open("input.txt") as f:
        return [line.strip() for line in f]


@pytest.fixture
def examples():
    return [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111",
    ]


@pytest.fixture
def examples_part1(examples: list[str]):
    return zip(
        examples,
        [
            98,
            89,
            78,
            92,
        ],
    )


@pytest.fixture
def examples_part2(examples: list[str]):
    return zip(
        examples,
        [
            987654321111,
            811111111119,
            434234234278,
            888911112111,
        ],
    )


def solution(example: str, n: int = 2) -> int:
    digits = [int(digit) for digit in example]
    num_digits = len(digits)
    start = 0
    max_digits: list[int] = []
    for end in range(num_digits - n, num_digits):
        candidates = digits[start : end + 1]
        idx, max_digit = max(enumerate(candidates), key=lambda x: x[1])
        max_digits.append(max_digit)
        start = idx + start + 1

    return int("".join([str(digit) for digit in max_digits]))


def test_solution_part1(examples_part1: list[tuple[str, int]]):
    for example, expected in examples_part1:
        assert solution(example) == expected


def test_solution_part2(examples_part2: list[tuple[str, int]]):
    for example, expected in examples_part2:
        assert solution(example, 12) == expected


def test_aoc_day03_part1(input_lines: list[str]):
    maxes = [solution(line) for line in input_lines]
    assert sum(maxes) == 17087


def test_aoc_day03_part2(input_lines: list[str]):
    maxes = [solution(line, 12) for line in input_lines]
    assert sum(maxes) == 169019504359949
