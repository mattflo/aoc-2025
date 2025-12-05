import pytest
from aocd import puzzle


@pytest.fixture
def input_lines() -> list[str]:
    return puzzle.input_data.split("\n")


@pytest.fixture
def examples():
    return puzzle.examples[0].input_data.split("\n")


@pytest.fixture
def examples_part_a(examples: list[str]):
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
def examples_part_b(examples: list[str]):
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


def test_solution_part_a(examples_part_a: list[tuple[str, int]]):
    for example, expected in examples_part_a:
        assert solution(example) == expected


def test_solution_part_b(examples_part_b: list[tuple[str, int]]):
    for example, expected in examples_part_b:
        assert solution(example, 12) == expected


def test_aoc_day03_part_a(input_lines: list[str]):
    maxes = [solution(line) for line in input_lines]
    puzzle.answer_a = sum(maxes)
    assert sum(maxes) == 17087


def test_aoc_day03_part_b(input_lines: list[str]):
    maxes = [solution(line, 12) for line in input_lines]
    puzzle.answer_b = sum(maxes)
    assert sum(maxes) == 169019504359949
