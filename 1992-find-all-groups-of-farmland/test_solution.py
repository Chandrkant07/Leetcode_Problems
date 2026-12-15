from solution import Solution


def solve(land):
    return sorted(Solution().findFarmland(land))


def test_example1():
    assert solve([[1, 0, 0], [0, 1, 1], [0, 1, 1]]) == [[0, 0, 0, 0], [1, 1, 2, 2]]


def test_example2():
    assert solve([[1, 1], [1, 1]]) == [[0, 0, 1, 1]]


def test_example3():
    assert solve([[0]]) == []


def test_single_farmland_cell():
    assert solve([[1]]) == [[0, 0, 0, 0]]


def test_single_row():
    assert solve([[1, 1, 0, 1]]) == [[0, 0, 0, 1], [0, 3, 0, 3]]


def test_single_column():
    assert solve([[1], [0], [1], [1]]) == [[0, 0, 0, 0], [2, 0, 3, 0]]


def test_diagonal_groups_are_separate():
    assert solve([[1, 0, 1], [0, 1, 0], [1, 0, 1]]) == [
        [0, 0, 0, 0],
        [0, 2, 0, 2],
        [1, 1, 1, 1],
        [2, 0, 2, 0],
        [2, 2, 2, 2],
    ]


def test_input_is_not_modified():
    land = [[1, 1], [0, 0]]
    solve(land)
    assert land == [[1, 1], [0, 0]]


def test_max_size_all_farmland():
    assert solve([[1] * 300 for _ in range(300)]) == [[0, 0, 299, 299]]


def test_max_size_checkerboard():
    land = [[(r + c) % 2 for c in range(300)] for r in range(300)]
    expected = [[r, c, r, c] for r in range(300) for c in range(300) if (r + c) % 2]
    assert solve(land) == expected
