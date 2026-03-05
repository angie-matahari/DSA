from typing import List
# brute force


def twoSum(nums: List[int], target: int) -> List[int]:
    for i, n in enumerate(nums):
        for j, c in enumerate(nums[i+1:]):
            if n + c == target:
                return [i, j + i + 1]
    return []


# two pass hash
def twoSum_2pass(nums: List[int], target: int) -> List[int]:
    hash_map = {
        n: i for i, n in enumerate(nums)
    }
    for i, n in enumerate(nums):
        complement = target - n
        if complement in hash_map and hash_map[complement] != i:
            return [i, hash_map[complement]]
    return []


def twoSum_1pass(nums: List[int], target: int) -> List[int]:
    hash_map = {}

    for i, n in enumerate(nums):
        complement = target - n
        if complement in hash_map:
            return i, hash_map[complement]
        else:
            hash_map[n] = i
    return []
