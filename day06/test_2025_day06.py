from math import prod
from itertools import groupby
import pytest
from aocd import puzzle


def parse_part_a(input_data: str) -> list[int]:
    lines = input_data.splitlines()
    rows = [line.split() for line in lines]
    transposed = list(zip(*rows[:-1]))
    transposed.append(rows[-1])
    return transposed


def calculate(rows: list[list[str]]) -> list[int]:
    results = []
    for i, group in enumerate(rows[:-1]):
        operands = map(int, group)
        operator_str = rows[-1][i]
        operator_fn = prod if operator_str == "*" else sum
        results.append(operator_fn(operands))
    return results


def test_examples():
    rows = parse_part_a(puzzle.examples[0].input_data)
    assert rows[0] == ("123", "45", "6")
    results = calculate(rows)
    assert results == [
        33210,
        490,
        4243455,
        401,
    ]


def test_aoc_day06_part_a():
    rows = parse_part_a(puzzle.input_data)
    results = calculate(rows)
    puzzle.answer_a = sum(results)
    assert sum(results) == 4583860641327


def parse_part_b(input_data: str) -> list[int]:
    lines = input_data.splitlines()
    operators = lines[-1].split()
    columns = ["".join(col) for col in zip(*lines[:-1])]
    groups = [
        [int(col) for col in cols]
        for not_blank, cols in groupby(columns, key=lambda c: not c.isspace())
        if not_blank
    ]
    groups.append(operators)
    return groups


def test_parse_part_b():
    results = parse_part_b(puzzle.examples[0].input_data)
    assert results[0] == [1, 24, 356]
    assert results[-1] == ["*", "+", "*", "+"]


def test_first_bit():
    input = """599 42 684 82  2 7856 
767 67 718 23 88 1167 
73  56 549 69 77 9682 
69   1  37  5 85   28 
+   +  *   *  +  +"""
    results = parse_part_b(input)
    assert results[0] == [5776, 9639, 97]
    assert results[1] == [465, 2761]


def test_aoc_day06_part_b():
    rows = parse_part_b(puzzle.input_data)
    results = calculate(rows)
    assert sum(results) == 11602774058280
    puzzle.answer_b = sum(results)
