from typing import List
from math import prod


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # The length of the input array
        length = len(nums)

        # The left and right arrays as described in the algorithm
        L, R, answer = [0] * length, [0] * length, [0] * length

        # L[i] contains the product of all the elements to the left
        # Note: for the element at index '0', there are no elements to the left,
        # so the L[0] would be 1
        L[0] = 1
        for i in range(1, length):

            # L[i - 1] already contains the product of elements to the left of 'i - 1'
            # Simply multiplying it with nums[i - 1] would give the product of all
            # elements to the left of index 'i'
            L[i] = nums[i - 1] * L[i - 1]

        # R[i] contains the product of all the elements to the right
        # Note: for the element at index 'length - 1', there are no elements to the right,
        # so the R[length - 1] would be 1
        R[length - 1] = 1
        for i in reversed(range(length - 1)):

            # R[i + 1] already contains the product of elements to the right of 'i + 1'
            # Simply multiplying it with nums[i + 1] would give the product of all
            # elements to the right of index 'i'
            R[i] = nums[i + 1] * R[i + 1]

        # Constructing the answer array
        for i in range(length):
            # For the first element, R[i] would be product except self
            # For the last element of the array, product except self would be L[i]
            # Else, multiple product of all elements to the left and to the right
            answer[i] = L[i] * R[i]

        return answer


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        for i, n in enumerate(nums):
            result.append(prod(nums[:i]) * prod(nums[i+1:]))
        return result


class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        result = False

        for i, n in range(1, len(nums)-1):
            result = nums[i-1] < nums[i] < nums[i+1]
            if result:
                break
        return result


class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        i, j = float("inf"), float("inf")
        for n in nums:
            if n <= i:
                i = n
            elif n <= j:
                j = n
            else:
                return True
        return False
    
from collections import Counter

class Solution:
    def compress(self, chars: List[str]) -> int:
        result = []
        counts = Counter(chars)
        for k, v in counts.items():
            result.append(k)
            if v > 1:
                result.append(str(v))
        chars = result
        print(chars)
        return len(result)
    

class Solution:
    def maxArea(self, height: List[int]) -> int:
        n = len(height)
        max_area = 0
        for i in range(n):
            for j in range(i+1,n):
                area = min(height[i], height[j]) * (j-i)
                max_area = max(area, max_area)
        return max_area
    

class Solution:
    def maxArea(self, height: List[int]) -> int:
        l = 0
        r = len(height) -1
        max_area = 0
        while l != r:
            area = min(height[l], height[r]) * (r - l)
            max_area = max(area, max_area)
            if height[l] > height[r]:
                r =+ 1
            elif height[l] < height[r]:
                l =+ 1
            else:
                l =+ 1
                r =+ 1
        return max_area

