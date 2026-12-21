import pytest

from solution import Solution


@pytest.mark.parametrize(
    "s1, s2, expected",
    [
        ("internationalization", "i18n", True),
        ("l123e", "44", True),
        ("a5b", "c5b", False),
        ("a", "a", True),
        ("a", "b", False),
        ("1", "z", True),
        ("2", "z", False),
        ("112s", "g841", True),
        ("ab", "a", False),
        ("123", "6", True),
        ("123", "15", True),
        ("123", "24", True),
        ("123", "123", True),
        ("99", "a98", True),
        ("a99", "99a", True),
    ],
)
def test_possibly_equals(s1, s2, expected):
    assert Solution().possiblyEquals(s1, s2) is expected
