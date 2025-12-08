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
    pairwise = list(combinations(nodes, 2))
    distances = []
    for a, b in pairwise:
        euclidean_distance = math.sqrt(
            (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2
        )
        distances.append((euclidean_distance, a, b))
    distances.sort()
    return distances


def initialize_dicts(nodes: list[Node]) -> tuple[dict[Node, int], dict[int, set[Node]]]:
    node_to_circuit: dict[Node, set[Node]] = {}

    for i, node in enumerate(nodes):
        node_to_circuit[node] = i

    circuit_to_nodes: dict[int, set[Node]] = {}

    for node, circuit in node_to_circuit.items():
        circuit_to_nodes[circuit] = set([node])

    return node_to_circuit, circuit_to_nodes


def merge_circuits(input_data: str, num_to_merge: int = None) -> tuple[int, Node, Node]:
    nodes = into_nodes(input_data)
    sorted_distances = into_pairwise_distances(nodes)
    node_to_circuit, circuit_to_nodes = initialize_dicts(nodes)

    last_pair = None
    for _, a, b in sorted_distances[:num_to_merge]:
        if len(circuit_to_nodes) == 1:
            break

        last_pair = (a, b)
        a_circuit = node_to_circuit[a]
        b_circuit = node_to_circuit[b]

        nodes_in_a_circuit = circuit_to_nodes.get(a_circuit)
        nodes_in_b_circuit = circuit_to_nodes.pop(b_circuit)

        for node in nodes_in_b_circuit:
            node_to_circuit[node] = a_circuit

        circuit_to_nodes[a_circuit] = nodes_in_a_circuit | nodes_in_b_circuit

    sorted_circuit_to_nodes = sorted(
        circuit_to_nodes.items(), key=lambda x: len(x[1]), reverse=True
    )

    product_of_three_largest_circuits = math.prod(
        len(x[1]) for x in sorted_circuit_to_nodes[:3]
    )

    return product_of_three_largest_circuits, last_pair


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
