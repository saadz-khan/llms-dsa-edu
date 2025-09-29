from typing import List

class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        # Calculate the absolute differences for all adjacent pairs including the circular connection
        max_diff = max(abs(nums[i] - nums[i - 1]) for i in range(len(nums)))
        return max_diff
