class Solution(object):
    def maxSum(self, grid, limits, k):
        """
        :type grid: List[List[int]]
        :type limits: List[int]
        :type k: int
        :rtype: int
        """
        n = len(grid)
        
        # Flatten and sort each row in descending order
        sorted_rows = []
        for i in range(n):
            row = sorted(grid[i], reverse=True)
            # Only consider up to limits[i] elements from each row
            sorted_rows.append(row[:limits[i]])
        
        # Flatten all valid elements into a single list
        all_elements = []
        for row in sorted_rows:
            all_elements.extend(row)
        
        # Sort all elements in descending order
        all_elements.sort(reverse=True)
        
        # Take the k largest elements (or all if k is larger)
        k = min(k, len(all_elements))
        return sum(all_elements[:k])