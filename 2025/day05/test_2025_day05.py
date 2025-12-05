import pytest
from aocd import puzzle


def expand_range(rng: tuple[int, int]) -> list[int]:
    start, end = rng
    return list(range(start, end + 1))


def consolidate_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    range_tuples = []

    for rng in ranges:
        consolidated = False
        start, end = rng
        for i, existing_tuple in enumerate(range_tuples):
            if start > existing_tuple[1]:
                continue
            elif end < existing_tuple[0]:
                continue
            elif start <= existing_tuple[1] and end >= existing_tuple[0]:
                range_tuples[i] = (
                    min(start, existing_tuple[0]),
                    max(end, existing_tuple[1]),
                )
                consolidated = True
                break
            elif start < existing_tuple[0] and end < existing_tuple[1]:
                range_tuples[i] = (start, existing_tuple[1])
                consolidated = True
                break
            elif end > existing_tuple[1] and start > existing_tuple[0]:
                range_tuples[i] = (existing_tuple[0], end)
                consolidated = True
                break
            elif start < existing_tuple[0] and end > existing_tuple[1]:
                range_tuples[i] = (start, end)
                consolidated = True
                break
        if not consolidated:
            range_tuples.append((start, end))
    return range_tuples


def into_tuples(ranges: list[str]) -> list[tuple[int, int, int]]:
    tuple_ranges = [tuple(map(int, rng.split("-"))) for rng in ranges]
    tuple_ranges_with_length = [(*rng, rng[1] - rng[0] + 1) for rng in tuple_ranges]
    # sort by start then length
    sorted_tuples = sorted(tuple_ranges_with_length, key=lambda x: (x[0], x[2]))
    without_length = [tuple(rng[:2]) for rng in sorted_tuples]
    return without_length


def id_in_some_range(id: int, ranges: list[tuple[int, int]]) -> bool:
    for rng in ranges:
        if id >= rng[0] and id <= rng[1]:
            return True
    return False


def compute_num_fresh(puzzle_input: str) -> int:
    fresh_id_ranges, available_ids_str = puzzle_input.split("\n\n")
    available_ids = [int(id) for id in available_ids_str.split("\n")]
    sorted_tuples = into_tuples(fresh_id_ranges.split("\n"))
    consolidated_tuples = consolidate_ranges(sorted_tuples)
    fresh_id_count = 0
    for id in available_ids:
        if id_in_some_range(id, consolidated_tuples):
            fresh_id_count += 1
    return fresh_id_count


def test_expand_range_is_inclusive():
    assert expand_range((3, 5)) == [3, 4, 5]


def test_into_tuples():
    fresh_id_ranges, _ = puzzle.examples[0].input_data.split("\n\n")
    split_ranges = fresh_id_ranges.split("\n")
    sorted_tuples = into_tuples(split_ranges)
    consolidated_tuples = consolidate_ranges(sorted_tuples)
    assert consolidated_tuples == [(3, 5), (10, 20)]


def test_consolidate_ranges():
    assert consolidate_ranges([(10, 14), (11, 12)]) == [(10, 14)]
    assert consolidate_ranges([(10, 14), (14, 15)]) == [(10, 15)]
    assert consolidate_ranges([(10, 14), (9, 12)]) == [(9, 14)]
    assert consolidate_ranges([(10, 14), (9, 15)]) == [(9, 15)]


def test_examples():
    assert compute_num_fresh(puzzle.examples[0].input_data) == 3


def test_aoc_day_05_part_a():
    answer = compute_num_fresh(puzzle.input_data)
    puzzle.answer_a = answer
    assert answer == 739


def test_aoc_day_05_part_b():
    puzzle_input = puzzle.input_data
    fresh_id_ranges, _ = puzzle_input.split("\n\n")
    sorted_tuples = into_tuples(fresh_id_ranges.split("\n"))
    consolidated_tuples = consolidate_ranges(sorted_tuples)
    total_fresh = 0
    for rng in consolidated_tuples:
        total_fresh += rng[1] - rng[0] + 1
    puzzle.answer_b = total_fresh
    assert total_fresh == 344486348901788
