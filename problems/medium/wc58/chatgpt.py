from typing import List

class Solution:
    def minCost(self, arr: List[int], brr: List[int], k: int) -> int:
        n = len(arr)
        
        # Cost without rearranging
        cost_no_rearrange = sum(abs(arr[i] - brr[i]) for i in range(n))
        
        # Sort both arrays for optimal pairing
        arr.sort()
        brr.sort()
        
        # Cost with rearrangement (must include k)
        cost_with_rearrange = sum(abs(arr[i] - brr[i]) for i in range(n)) + k
        
        # Return the minimum cost
        return min(cost_no_rearrange, cost_with_rearrange)
