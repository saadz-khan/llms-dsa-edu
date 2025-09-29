class Solution(object):
    def sortMatrix(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[List[int]]
        """
        n = len(grid)
        
        # Process bottom-left triangle (including main diagonal): sort diagonals in non-increasing order
        for d in range(n):
            diagonal = []
            i, j = d, 0
            while i < n and j < n:
                diagonal.append(grid[i][j])
                i += 1
                j += 1
            diagonal.sort(reverse=True)
            # Place back the sorted values
            i, j = d, 0
            idx = 0
            while i < n and j < n:
                grid[i][j] = diagonal[idx]
                i += 1
                j += 1
                idx += 1
        
        # Process top-right triangle (excluding main diagonal): sort diagonals in non-decreasing order
        for d in range(1, n):
            diagonal = []
            i, j = 0, d
            while i < n and j < n:
                diagonal.append(grid[i][j])
                i += 1
                j += 1
            diagonal.sort()
            # Place back the sorted values
            i, j = 0, d
            idx = 0
            while i < n and j < n:
                grid[i][j] = diagonal[idx]
                i += 1
                j += 1
                idx += 1
        
        return grid
