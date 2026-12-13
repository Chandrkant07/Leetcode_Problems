from solution import Solution


def test_example_1():
    assert Solution().replaceDigits("a1c1e1") == "abcdef"


def test_example_2():
    assert Solution().replaceDigits("a1b2c3d4e") == "abbdcfdhe"


def test_single_letter():
    assert Solution().replaceDigits("a") == "a"


def test_zero_shift():
    assert Solution().replaceDigits("x0") == "xx"


def test_shift_to_z():
    assert Solution().replaceDigits("q9") == "qz"


def test_max_length():
    s = "a1" * 50
    assert Solution().replaceDigits(s) == "ab" * 50
