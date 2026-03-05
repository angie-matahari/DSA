from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        max_area = 0
        while (l < r):
            print(f"l: {l}, r: {r}")
            area = min(height[l], height[r]) * (r - l)
            max_area = max(area, max_area)
            print(f"Current area: {area}, Max area: {max_area}")
            # leet thinks this should be <=, check why
            if height[l] < height[r]:
                print(f"Moving left pointer from {l} to {l+1}")
                l += 1
                print(f"l is now {l}")
            elif height[l] > height[r]:
                print(f"Moving right pointer from {r} to {r-1}")
                r -= 1
            else:
                print(f"Both heights equal, moving both pointers: l from {l} to {l+1}, r from {r} to {r-1}")
                l += 1
                r -= 1
        return max_area



if __name__ == "__main__":
    height = [1,2,4,3]
    # [7,1,5,3,6,4]
    # [7,6,4,3,1]
    # [4,7,1,2]
    # [1, 2]
    solution = Solution()
    print(f"Max area (Solution): {solution.maxArea(height)}")




class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        operations = 0
        i = 0
        length = len(nums)
        
        while i < length:
            print(f'index is {i}')
            print(f'length is {length}')
            print(f'values is {nums[i]}')
            rem = k - nums[i]
            print(f'rem is {rem}')
            # nxt_val = nums[]
            try:
                index = nums.index(rem)
                nums.pop(index)
                nums.pop(i)
                print(f'found rem at {index}')
                print(f'nums is now {nums}')
                operations += 1
                print(f'num of operations is {operations}')
            except ValueError:
                continue
            i += 1
            length = len(nums)
        return operations
        

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        operations = 0
        i = 0
        length = len(nums)
        
        for i in range(length):
            if nums[i] == 0:
                continue
            for j in range(i+1, length):
                if nums[j] == 0:
                    continue
                if nums[i] + nums[j] == k:
                    nums[i] = 0
                    nums[j] = 0
                    operations += 1
                    break
        return operations


class SolutionBad:
    def maxOperations(self, nums: List[int], k: int) -> int:
        operations = 0
        i = 0
        length = len(nums)
        
        while i < length:
            if nums[i] == 0:
                continue
            # print(f'index is {i}')
            # print(f'length is {length}')
            # print(f'values is {nums[i]}')
            rem = k - nums[i]
            # print(f'rem is {rem}')
            # nxt_val = nums[]
            try:
                index = nums[i+1:].index(rem)
                nums[index+1+i] = 0
                nums[i] = 0
                # print(f'found rem at {index+1+i}')
                # print(f'nums is now {nums}')
                operations += 1
                continue
                # print(f'num of operations is {operations}')
            except ValueError:
                continue
            finally:
                i += 1
        return operations


class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        operations = 0
        hash_map = {}
        for n in nums:
            if n not in hash_map:
                hash_map[n] = 0
            hash_map[n] += 1

        for i in range(len(nums)):
            complement = k - nums[i]
            current = nums[i]
            if current == complement and hash_map[current] < 2:
                continue
            if hash_map.get(complement, 0) > 0 and hash_map[current] > 0:
                hash_map[current] -= 1
                hash_map[complement] -= 1
                operations += 1
        return operations
    

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        operations = 0
        hash_map = {}

        for i in range(len(nums)):
            complement = k - nums[i]
            current = nums[i]
            if current not in hash_map:
                hash_map[current] = 0
            if hash_map.get(complement, 0) > 0:
                hash_map[complement] -= 1
                operations += 1
            else:
                hash_map[current] += 1
        return operations
    

class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        max_count = 0
        vowels = ['a', 'e', 'i', 'o', 'u']
        for i in range(len(s) - k +1):
            count = 0
            for j in range(i, k+i, 1):
                if s[j] in vowels:
                    count += 1
            max_count = count if count >= max_count else max_count
        return max_count


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        max_length = 0
        for i in range(len(nums)):
            length = 0
            swaps = 0
            while swaps < k and length + i < len(nums):
                if nums[length + i] == 0:
                    swaps += 1
                length += 1
            max_length = max(length, max_length)
        return max_length
        