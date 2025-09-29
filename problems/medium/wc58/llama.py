class Solution:
    def minCost(self, arr: List[int], brr: List[int], k: int) -> int:
        n = len(arr)
        
        # Calculate the cost without using Operation 1
        cost_without_op1 = sum(abs(a - b) for a, b in zip(arr, brr))
        
        # Calculate the cost using Operation 1
        arr.sort()
        brr.sort()
        cost_with_op1 = k + sum(abs(a - b) for a, b in zip(arr, brr))
        
        # Return the minimum cost
        return min(cost_without_op1, cost_with_op1)
