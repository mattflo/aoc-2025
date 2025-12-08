import pytest
import math
from itertools import combinations
from aocd import puzzle

type Node = tuple[int, int, int]


def into_nodes(input_data: str) -> list[Node]:
    return [
        (int(x), int(y), int(z))
        for x, y, z in [line.split(",") for line in input_data.splitlines()]
    ]


def into_pairwise_distances(nodes: list[Node]) -> list[tuple[float, Node, Node]]:
    return sorted((math.dist(a, b), a, b) for a, b in combinations(nodes, 2))


def merge_circuits(
    input_data: str,
    num_to_merge: int | None = None,
) -> tuple[int, tuple[Node, Node]]:
    nodes = into_nodes(input_data)
    sorted_distances = into_pairwise_distances(nodes)

    parent = {n: n for n in nodes}
    size = {n: 1 for n in nodes}

    def find(x: Node) -> Node:
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    last_pair = None
    for _, a, b in sorted_distances[:num_to_merge]:
        ra, rb = find(a), find(b)
        if ra != rb:
            last_pair = (a, b)
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            if size[ra] == len(nodes):
                break

    root_sizes = sorted((size[n] for n in nodes if parent[n] == n), reverse=True)
    return math.prod(root_sizes[:3]), last_pair


def test_example_part_a():
    total, _ = merge_circuits(puzzle.examples[0].input_data, 10)
    assert total == 40


def test_aoc_day08_part_a():
    total, _ = merge_circuits(puzzle.input_data, 1000)
    puzzle.answer_a = total
    assert total == 66640


def test_example_part_b():
    _, last_pair = merge_circuits(puzzle.examples[0].input_data)
    assert last_pair == ((216, 146, 977), (117, 168, 530))
    assert last_pair[0][0] * last_pair[1][0] == (216 * 117)


def test_aoc_day08_part_b():
    _, last_pair = merge_circuits(puzzle.input_data)
    assert last_pair == ((4731, 29493, 96100), (16676, 33131, 94343))
    product_of_x = last_pair[0][0] * last_pair[1][0]
    puzzle.answer_b = product_of_x
    assert product_of_x == (4731 * 16676)
