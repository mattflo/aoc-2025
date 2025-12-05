import pytest
from aocd import puzzle


def consolidate_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    result = []
    for start, end in ranges:
        for i, (ex_start, ex_end) in enumerate(result):
            if start <= ex_end and end >= ex_start:
                result[i] = (min(start, ex_start), max(end, ex_end))
                break
        else:
            result.append((start, end))
    return result


def into_tuples(ranges: list[str]) -> list[tuple[int, int, int]]:
    tuple_ranges = [tuple(map(int, rng.split("-"))) for rng in ranges]
    return sorted(tuple_ranges)


def compute_num_fresh(puzzle_input: str) -> tuple[int, list[tuple[int, int]]]:
    fresh_id_ranges, available_ids_str = puzzle_input.split("\n\n")
    available_ids = [int(id) for id in available_ids_str.split("\n")]
    sorted_tuples = into_tuples(fresh_id_ranges.split("\n"))
    consolidated_tuples = consolidate_ranges(sorted_tuples)
    fresh_count = sum(
        any(start <= id <= end for start, end in consolidated_tuples)
        for id in available_ids
    )
    return fresh_count, consolidated_tuples


def test_consolidate_ranges_example():
    _, consolidated_tuples = compute_num_fresh(puzzle.examples[0].input_data)
    assert consolidated_tuples == [(3, 5), (10, 20)]


def test_consolidate_ranges():
    assert consolidate_ranges([(10, 14), (11, 12)]) == [(10, 14)]
    assert consolidate_ranges([(10, 14), (14, 15)]) == [(10, 15)]
    assert consolidate_ranges([(10, 14), (9, 12)]) == [(9, 14)]
    assert consolidate_ranges([(10, 14), (9, 15)]) == [(9, 15)]


def test_examples():
    fresh_count, _ = compute_num_fresh(puzzle.examples[0].input_data)
    assert fresh_count == 3


def test_aoc_day_05_part_a():
    fresh_count, _ = compute_num_fresh(puzzle.input_data)
    puzzle.answer_a = fresh_count
    assert fresh_count == 739


def test_aoc_day_05_part_b():
    _, consolidated_tuples = compute_num_fresh(puzzle.input_data)
    total_fresh = sum(end - start + 1 for start, end in consolidated_tuples)
    puzzle.answer_b = total_fresh
    assert total_fresh == 344486348901788
