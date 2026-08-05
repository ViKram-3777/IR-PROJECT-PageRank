import pytest

from app import calculate_pagerank


def make(links):
    """Build blogger dicts from {id: [ids it links to]}."""
    return [{'id': i, 'name': f'B{i}', 'links_to': list(t), 'pagerank': 0} for i, t in links.items()]


def ranks(bloggers):
    return {b['id']: b['pagerank'] for b in bloggers}


def test_empty_network():
    assert calculate_pagerank([]) == []


def test_cycle_gives_equal_ranks():
    r = ranks(calculate_pagerank(make({1: [2], 2: [3], 3: [1]})))
    for value in r.values():
        assert value == pytest.approx(1 / 3)


def test_ranks_sum_to_one_with_dangling_node():
    # Blogger 3 links to nobody. Before the fix its rank leaked away.
    r = ranks(calculate_pagerank(make({1: [3], 2: [3], 3: []})))
    assert sum(r.values()) == pytest.approx(1.0)
    assert r[3] > r[1] == pytest.approx(r[2])


def test_matches_hand_computed_values():
    # 1 <-> 2, and 3 -> 1. With d = 0.85, N = 3:
    #   PR3 = 0.05, PR2 = 0.05 + 0.85*PR1, PR1 = 0.05 + 0.85*(PR2 + PR3)
    pr3 = 0.05
    pr1 = (0.05 + 0.85 * 0.05 + 0.85 * pr3) / (1 - 0.85 ** 2)
    pr2 = 0.05 + 0.85 * pr1
    r = ranks(calculate_pagerank(make({1: [2], 2: [1], 3: [1]})))
    assert r[1] == pytest.approx(pr1)
    assert r[2] == pytest.approx(pr2)
    assert r[3] == pytest.approx(pr3)


def test_self_links_and_unknown_ids_are_ignored():
    clean = ranks(calculate_pagerank(make({1: [2], 2: [1]})))
    messy = ranks(calculate_pagerank(make({1: [1, 2, 2, 99], 2: [1]})))
    assert messy == pytest.approx(clean)


def test_sorted_highest_first():
    result = calculate_pagerank(make({1: [3], 2: [3], 3: [1]}))
    values = [b['pagerank'] for b in result]
    assert values == sorted(values, reverse=True)
