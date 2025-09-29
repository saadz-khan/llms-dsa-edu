from typing import List

class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        n = len(nums)
        max_diff = float('-inf')
        
        # Calculate the maximum absolute difference between adjacent elements
        for i in range(n):
            max_diff = max(max_diff, abs(nums[i] - nums[(i + 1) % n]))
        
        return max_diff
