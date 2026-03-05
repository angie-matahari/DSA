from two_sum import twoSum, twoSum_1pass, twoSum_2pass


def test_brute_force_two_sum():
    assert sorted(twoSum([2, 7, 11, 15], 9)) == sorted([0, 1])
    assert sorted(twoSum([3, 2, 4], 6)) == sorted([1, 2])
    assert sorted(twoSum([3, 3], 6)) == sorted([0, 1])
    assert sorted(twoSum([], 9)) == sorted([])
    assert sorted(twoSum([8, 5, 7], 0)) == sorted([])


def test_two_pass_two_sum():
    print(twoSum_2pass([3, 3], 6))
    assert sorted(twoSum_2pass([2, 7, 11, 15], 9)) == sorted([0, 1])
    assert sorted(twoSum_2pass([3, 2, 4], 6)) == sorted([1, 2])
    assert sorted(twoSum_2pass([3, 3], 6)) == sorted([0, 1])
    assert sorted(twoSum_2pass([], 9)) == sorted([])
    assert sorted(twoSum_2pass([8, 5, 7], 0)) == sorted([])


def test_one_pass_two_sum():
    assert sorted(twoSum_1pass([2, 7, 11, 15], 9)) == sorted([0, 1])
    assert sorted(twoSum_1pass([3, 2, 4], 6)) == sorted([1, 2])
    assert sorted(twoSum_1pass([3, 3], 6)) == sorted([0, 1])
    assert sorted(twoSum_1pass([], 9)) == sorted([])
    assert sorted(twoSum_1pass([8, 5, 7], 0)) == sorted([])
