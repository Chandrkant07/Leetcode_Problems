import pytest
from solution import Solution


@pytest.mark.parametrize("s,expected", [
    ("H..H", 2),
    (".H.H.", 1),
    (".HHH.", -1),
    ("H", -1),
    (".", 0),
    ("HH", -1),
    ("H.H", 1),
    (".H.", 1),
    ("..", 0),
    ("H.HH.H", 2),
])
def test_examples(s, expected):
    assert Solution().minimumBuckets(s) == expected


def test_large():
    assert Solution().minimumBuckets("H." * 50000) == 25000
