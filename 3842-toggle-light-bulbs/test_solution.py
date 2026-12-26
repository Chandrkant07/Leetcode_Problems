from solution import Solution


def test_example1():
    assert Solution().toggleLightBulbs([10, 30, 20, 10]) == [20, 30]


def test_example2():
    assert Solution().toggleLightBulbs([100, 100]) == []


def test_single():
    assert Solution().toggleLightBulbs([1]) == [1]


def test_odd_number_of_toggles_stays_on():
    assert Solution().toggleLightBulbs([5, 5, 5]) == [5]


def test_all_bulbs_sorted():
    assert Solution().toggleLightBulbs(list(range(100, 0, -1))) == list(range(1, 101))
