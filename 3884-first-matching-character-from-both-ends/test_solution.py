import pytest
from solution import Solution


@pytest.mark.parametrize("s,expected", [
    ("abcacbd", 1),
    ("abc", 1),
    ("abcdab", -1),
    ("a", 0),
    ("aa", 0),
    ("ab", -1),
    ("abba", 0),
    ("abcd", -1),
])
def test_examples(s, expected):
    assert Solution().firstMatchingIndex(s) == expected
