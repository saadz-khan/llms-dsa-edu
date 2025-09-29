from typing import List

class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return 0
        
        max_diff = 0
        
        # Check all adjacent pairs including the circular connection
        for i in range(n):
            next_idx = (i + 1) % n  # Circular indexing
            diff = abs(nums[i] - nums[next_idx])
            max_diff = max(max_diff, diff)
        
        return max_diff