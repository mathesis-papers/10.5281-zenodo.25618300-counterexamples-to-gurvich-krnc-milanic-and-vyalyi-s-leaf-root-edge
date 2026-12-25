import itertools
import json
from collections import deque


def spider(arm_length, arm_count):
    graph = {vertex: set() for vertex in range(1 + arm_length * arm_count)}
    for arm in range(arm_count):
        previous = 0
        for depth in range(arm_length):
            vertex = 1 + arm * arm_length + depth
            graph[previous].add(vertex)
            graph[vertex].add(previous)
            previous = vertex
    return graph


def oriented_paths(graph, edge_count):
    def extend(path):
        if len(path) == edge_count + 1:
            yield tuple(path)
            return
        for neighbor in sorted(graph[path[-1]]):
            if neighbor not in path:
                yield from extend(path + [neighbor])

    for vertex in sorted(graph):
        yield from extend([vertex])


def connected_outside(graph, image, start, target):
    pending = deque([start])
    reached = {start}
    while pending:
        vertex = pending.popleft()
        if vertex == target:
            return True
        for neighbor in graph[vertex] - image - reached:
            reached.add(neighbor)
            pending.append(neighbor)
    return False


def all_copies(graph, arm_length):
    for path in oriented_paths(graph, 2 * arm_length):
        for isolated in sorted(set(graph) - set(path)):
            yield (isolated,) + path


def check_case(arm_length, arm_count):
    graph = spider(arm_length, arm_count)
    copies = 0
    avoidable = 0
    simplicial = 0
    extensions = 0
    nonclosable = 0
    for copy in all_copies(graph, arm_length):
        image = set(copy)
        assert len(image) == 2 * arm_length + 2
        assert all(copy[index + 1] in graph[copy[index]] for index in range(1, 2 * arm_length + 1))
        assert copy[arm_length + 1] == 0
        copies += 1
        this_extensions = 0
        this_nonclosable = 0
        for first in sorted(graph[copy[0]] - image):
            for second in sorted(graph[copy[arm_length + 1]] - image):
                if first == second:
                    continue
                this_extensions += 1
                if not connected_outside(graph, image, first, second):
                    this_nonclosable += 1
        extensions += this_extensions
        nonclosable += this_nonclosable
        avoidable += this_nonclosable == 0
        simplicial += this_extensions == 0
    assert copies == arm_count * (arm_count - 1) * (arm_count - 2) * arm_length
    if arm_length >= 2 and arm_count >= 4:
        assert avoidable == 0
    else:
        assert avoidable > 0
    return {
        'arm_length': arm_length,
        'arm_count': arm_count,
        'vertices': len(graph),
        'labelled_copies': copies,
        'avoidable_copies': avoidable,
        'simplicial_copies': simplicial,
        'extensions': extensions,
        'nonclosable_extensions': nonclosable,
    }


def baseline_permutation_check():
    graph = spider(2, 4)
    independent = {
        copy for copy in itertools.permutations(graph, 6)
        if all(copy[index + 1] in graph[copy[index]] for index in range(1, 5))
    }
    assert independent == set(all_copies(graph, 2))
    displayed = (5, 2, 1, 0, 3, 4)
    assert displayed in independent
    assert 6 in graph[displayed[0]] and 7 in graph[displayed[3]]
    assert 6 not in displayed and 7 not in displayed
    assert not connected_outside(graph, set(displayed), 6, 7)
    assert len(independent) == 48
    return {'vertices': 9, 'permutations_tested': 60480, 'labelled_copies': 48}


def minimum_tree(length, index, remove_one=False):
    graph = {v: set() for v in range(length + 1)}
    def edge(u, v):
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)
    for v in range(length):
        edge(v, v + 1)
    for center in sorted({index, length - index}):
        for _ in range(2):
            if remove_one:
                remove_one = False
                continue
            p = len(graph)
            edge(center, p)
            edge(p, p + 1)
    return graph


def count(graph, length, index):
    copies = avoidable = 0
    for path in oriented_paths(graph, length):
        for z in set(graph) - set(path):
            copies += 1
            image = set(path) | {z}
            avoidable += all(connected_outside(graph, image, x, y)
                             for x in graph[z] - image
                             for y in graph[path[index]] - image if x != y)
    assert copies
    return copies, avoidable


def extremal_examples():
    rows = []
    for length in range(4, 13):
        for index in range(2, length - 1):
            graph = minimum_tree(length, index)
            assert len(graph) == length + 1 + 4 * len({index, length - index})
            copies, avoidable = count(graph, length, index)
            assert not avoidable
            assert count(minimum_tree(length, index, True), length, index)[1]
            for boundary in (0, 1, length - 1, length):
                assert count(graph, length, boundary)[1]
            rows.append(dict(length=length, index=index, order=len(graph),
                             copies=copies, avoidable=avoidable))
    return rows


def main():
    cases = [check_case(length, arms) for length in range(2, 7) for arms in range(3, 7)]
    controls = [check_case(1, arms) for arms in range(3, 7)]
    result = {
        'minimum_tree_examples': extremal_examples(),
        'statement': 'S(k,m) confines the deleted path rooted at 0 and k+1 for the checked k>=2,m>=4 cases.',
        'method': 'Enumerate all oriented paths, place the isolated vertex at every remaining vertex, and test every extension by breadth-first search outside the entire image.',
        'cases': cases,
        'one_edge_arm_controls': controls,
        'baseline_independent_permutations': baseline_permutation_check(),
        'all_assertions_passed': True,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
