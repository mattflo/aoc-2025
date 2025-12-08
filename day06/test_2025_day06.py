from functools import reduce
import pytest
from aocd import puzzle


def parse_part_a(input_data: str) -> list[int]:
    lines = input_data.splitlines()

    rows = []
    for i, line in enumerate(lines):
        rows.append(line.split())

    transposed = []
    for i in range(len(rows[0])):
        transposed.append([row[i] for row in rows[:-1]])

    transposed.append(rows[-1])
    return transposed


def calculate(rows: list[list[str]]) -> list[int]:
    results = []
    for i, group in enumerate(rows[:-1]):
        operator_str = rows[-1][i]
        operands = map(int, group)
        if operator_str == "*":
            result = reduce(lambda x, y: x * y, operands)
        elif operator_str == "+":
            result = reduce(lambda x, y: x + y, operands)
        results.append(result)
    return results


def test_examples():
    rows = parse_part_a(puzzle.examples[0].input_data)
    assert rows[0] == ["123", "45", "6"]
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
    numbers = []
    for i in range(len(lines[0])):
        number = ""
        for line in lines[:-1]:
            number += line[i]
        if number.strip():
            numbers.append(int(number))
        else:
            numbers.append("|")
    collecting = []
    collected = []
    for n in numbers:
        if n == "|":
            collected.append(collecting)
            collecting = []
        else:
            collecting.append(n)
    collected.append(collecting)

    collected.append(operators)
    return collected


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
