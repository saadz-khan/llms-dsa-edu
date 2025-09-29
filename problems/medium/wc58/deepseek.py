from typing import List

class Solution:
    def minCost(self, arr: List[int], brr: List[int], k: int) -> int:
        # If arrays are already equal, cost is 0
        if arr == brr:
            return 0
        
        # Cost without any rearrangement
        cost_without_rearrange = sum(abs(a - b) for a, b in zip(arr, brr))
        
        # Cost with rearrangement: sort both arrays and compute sum of absolute differences
        arr_sorted = sorted(arr)
        brr_sorted = sorted(brr)
        cost_with_rearrange = k + sum(abs(a - b) for a, b in zip(arr_sorted, brr_sorted))
        
        # Return the minimum of the two options
        return min(cost_without_rearrange, cost_with_rearrange)
