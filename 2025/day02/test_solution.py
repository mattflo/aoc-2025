import pytest
import re
from typing import Callable
from assertpy import assert_that


@pytest.fixture
def input_ranges() -> list[str]:
    with open("input.txt", "r") as f:
        return f.read().split(",")


@pytest.fixture
def example_ranges() -> list[str]:
    return [
        "11-22",
        "95-115",
        "998-1012",
        "1188511880-1188511890",
        "222220-222224",
        "1698522-1698528",
        "446443-446449",
        "38593856-38593862",
        "565653-565659",
        "824824821-824824827",
        "2121212118-2121212124",
    ]


def is_valid_part1(id: int) -> bool:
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


def is_valid_part2(id: int) -> bool:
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


def test_aoc_day_02_part_1(input_ranges: list[str]):
    invalids: list[int] = [
        item 
        for rng in input_ranges 
        for item in expand(rng, is_valid_part1)[1]
    ]  # fmt: skip

    assert_that(sum(invalids)).is_equal_to(44487518055)


def test_aoc_day_02_part_2(input_ranges: list[str]):
    invalids: list[int] = [
        item 
        for rng in input_ranges 
        for item in expand(rng, is_valid_part2)[1]
    ]  # fmt: skip

    assert_that(sum(invalids)).is_equal_to(53481866137)


def test_first_n_repeats_entirely():
    assert_that(first_n_repeats_entirely(2121212121, 2)).is_true()
    assert_that(first_n_repeats_entirely(2121212121, 3)).is_false()
    assert_that(first_n_repeats_entirely(2121212121, 5)).is_false()


def test_prime_factors():
    assert_that(prime_factors_for_length_of_id(2121212121)).is_equal_to([2, 5])
    assert_that(prime_factors_for_length_of_id(21)).is_equal_to([])
    assert_that(prime_factors_for_length_of_id(123)).is_equal_to([])
    assert_that(prime_factors_for_length_of_id(1234)).is_equal_to([2])


def test_is_valid_part2():
    assert_that(is_valid_part2(2121212121)).is_false()


def test_examples_part_1(example_ranges: list[str]):
    invalid = set()
    for range in example_ranges:
        _, invalid_ids = expand(range, is_valid_part1)
        invalid.update(invalid_ids)

    assert_that(sum(invalid)).is_equal_to(1227775554)


def test_examples_part_2(example_ranges: list[str]):
    invalid = set()
    for range in example_ranges:
        _, invalid_ids = expand(range, is_valid_part2)
        invalid.update(invalid_ids)

    assert_that(sum(invalid)).is_equal_to(4174379265)


def test_is_valid():
    assert_that(is_valid_part2(1)).is_true()
    assert_that(is_valid_part2(111)).is_false()
    assert_that(is_valid_part2(1111)).is_false()
    assert_that(is_valid_part2(1112)).is_true()
    assert_that(is_valid_part2(1212)).is_false()
    assert_that(is_valid_part2(121200)).is_true()


def test_show_all_in_range_part_1():
    ids, _ = expand("95-115", is_valid_part1)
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
