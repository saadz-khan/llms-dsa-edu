from typing import List
import heapq

class Solution:
    def minCost(self, arr: List[int], brr: List[int], k: int) -> int:
        n = len(arr)
        # If k is extremely large, we should never rearrange the array
        if k >= 2 * 10**10:
            return sum(abs(arr[i] - brr[i]) for i in range(n))
            
        # Frequencies of elements in brr
        brr_freq = {}
        for num in brr:
            brr_freq[num] = brr_freq.get(num, 0) + 1
            
        # Frequencies of elements in arr
        arr_freq = {}
        for num in arr:
            arr_freq[num] = arr_freq.get(num, 0) + 1
        
        # If we don't rearrange (apply no split operations)
        cost_without_rearrange = sum(abs(arr[i] - brr[i]) for i in range(n))
        
        # If we optimally rearrange (apply one split operation)
        cost_with_rearrange = k  # Cost of one split operation
        
        # Count elements that need to be changed
        excess = []  # Elements in arr that exceed what we need
        deficit = []  # Elements we need more of in arr
        
        # Calculate excess and deficit
        all_values = set(arr_freq.keys()) | set(brr_freq.keys())
        for val in all_values:
            diff = arr_freq.get(val, 0) - brr_freq.get(val, 0)
            if diff > 0:  # We have more of this element than needed
                excess.extend([val] * diff)
            elif diff < 0:  # We need more of this element
                deficit.extend([val] * (-diff))
        
        # If there's nothing to change, we're already done
        if not excess:
            return min(0, cost_without_rearrange)
            
        # Sort excess and deficit for optimal matching
        excess.sort()
        deficit.sort()
        
        # Calculate cost of transforming excess elements to deficit elements
        transformation_cost = 0
        for i in range(len(excess)):
            transformation_cost += abs(excess[i] - deficit[i])
            
        cost_with_rearrange += transformation_cost
        
        # Return the minimum cost strategy
        return min(cost_without_rearrange, cost_with_rearrange)