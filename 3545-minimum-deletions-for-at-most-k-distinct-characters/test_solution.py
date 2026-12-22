from solution import Solution


def test_example1():
    assert Solution().minDeletion("abc", 2) == 1


def test_example2():
    assert Solution().minDeletion("aabb", 2) == 0


def test_example3():
    assert Solution().minDeletion("yyyzz", 1) == 2


def test_single_char():
    assert Solution().minDeletion("a", 1) == 0


def test_k_larger_than_distinct():
    assert Solution().minDeletion("abcd", 16) == 0


def test_removes_smallest_groups():
    # freqs: a=4, b=3, c=2, d=1 -> keep a,b; delete c,d = 3
    assert Solution().minDeletion("aaaabbbccd", 2) == 3


def test_all_distinct_k1():
    assert Solution().minDeletion("abcdefghijklmnop", 1) == 15
