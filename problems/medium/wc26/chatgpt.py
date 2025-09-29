import heapq

class Solution(object):
    def maxSum(self, grid, limits, k):
        """
        :type grid: List[List[int]]
        :type limits: List[int]
        :type k: int
        :rtype: int
        """
        
        # This will hold the sums of the elements we pick
        max_elements = []
        
        # Iterate over each row
        for i in range(len(grid)):
            # Sort the row in descending order to pick the largest elements first
            grid[i].sort(reverse=True)
            
            # Take at most `limits[i]` elements from row `i`
            max_elements.extend(grid[i][:limits[i]])
        
        # Now we need to pick at most `k` largest elements from the max_elements list
        max_elements.sort(reverse=True)
        
        # Take the sum of the first `k` elements from the sorted list
        return sum(max_elements[:k])
