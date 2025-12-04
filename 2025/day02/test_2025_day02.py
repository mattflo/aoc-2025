import pytest
from aocd import puzzle
import re
from typing import Callable
from assertpy import assert_that


def is_valid_part_a(id: int) -> bool:
    length = len(str(id))
    if length % 2 == 1:
        return True

    first_half = str(id)[: length // 2]
    second_half = str(id)[length // 2 :]
    return first_half != second_half


def first_n_repeats_entirely(id: int, n: int) -> bool:
    id_str = str(id)
    first_n_pattern = id_str[:n]
    return re.fullmatch(f"({first_n_pattern})*", id_str)


def prime_factors_for_length_of_id(id: int) -> list[int]:
    length = len(str(id))
    return [i for i in range(2, length) if length % i == 0]


def is_valid_part_b(id: int) -> bool:
    length = len(str(id))
    if length == 1:
        return True

    unique_digits = set([digit for digit in str(id)])
    if len(unique_digits) == 1:
        return False

    primes = prime_factors_for_length_of_id(id)
    return not any(first_n_repeats_entirely(id, prime) for prime in primes)


def expand(rng: str, validate_fn: Callable[[int], bool]) -> tuple[list[int], list[int]]:
    start, end = rng.split("-")
    expanded_ids = list(range(int(start), int(end) + 1))
    invalid_ids = [id for id in expanded_ids if not validate_fn(id)]
    return expanded_ids, invalid_ids


@pytest.mark.focus
def test_aoc_day_02_part_a():
    invalids: list[int] = [
        item 
        for rng in puzzle.input_data.split(",")
        for item in expand(rng, is_valid_part_a)[1]
    ]  # fmt: skip

    puzzle.answer_a = sum(invalids)
    assert sum(invalids) == 44487518055


def test_aoc_day_02_part_b():
    invalids: list[int] = [
        item 
        for rng in puzzle.input_data.split(",")
        for item in expand(rng, is_valid_part_b)[1]
    ]  # fmt: skip

    puzzle.answer_b = sum(invalids)
    assert sum(invalids) == 53481866137


def test_first_n_repeats_entirely():
    assert_that(first_n_repeats_entirely(2121212121, 2)).is_true()
    assert_that(first_n_repeats_entirely(2121212121, 3)).is_false()
    assert_that(first_n_repeats_entirely(2121212121, 5)).is_false()


def test_prime_factors():
    assert_that(prime_factors_for_length_of_id(2121212121)).is_equal_to([2, 5])
    assert_that(prime_factors_for_length_of_id(21)).is_equal_to([])
    assert_that(prime_factors_for_length_of_id(123)).is_equal_to([])
    assert_that(prime_factors_for_length_of_id(1234)).is_equal_to([2])


def test_is_valid_part_b():
    assert_that(is_valid_part_b(2121212121)).is_false()


def test_examples_part_a():
    invalid = set()
    for range in puzzle.examples[0].input_data.split(","):
        _, invalid_ids = expand(range, is_valid_part_a)
        invalid.update(invalid_ids)

    assert_that(sum(invalid)).is_equal_to(1227775554)


def test_examples_part_b():
    invalid = set()
    for range in puzzle.examples[0].input_data.split(","):
        _, invalid_ids = expand(range, is_valid_part_b)
        invalid.update(invalid_ids)

    assert_that(sum(invalid)).is_equal_to(4174379265)


def test_is_valid():
    assert_that(is_valid_part_b(1)).is_true()
    assert_that(is_valid_part_b(111)).is_false()
    assert_that(is_valid_part_b(1111)).is_false()
    assert_that(is_valid_part_b(1112)).is_true()
    assert_that(is_valid_part_b(1212)).is_false()
    assert_that(is_valid_part_b(121200)).is_true()


def test_show_all_in_range_part_a():
    ids, _ = expand("95-115", is_valid_part_a)
    assert_that(ids).is_equal_to(
        [
            95,
            96,
            97,
            98,
            99,
            100,
            101,
            102,
            103,
            104,
            105,
            106,
            107,
            108,
            109,
            110,
            111,
            112,
            113,
            114,
            115,
        ]
    )


# @pytest.mark.focus
# def test_aocd(example_ranges: list[str]):
#     print(example_ranges)
#     print(puzzle.examples[0].input_data.split(","))
