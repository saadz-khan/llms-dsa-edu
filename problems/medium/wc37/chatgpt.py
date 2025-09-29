class Solution(object):
    def sortMatrix(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[List[int]]
        """
        
        n = len(grid)
        
        # Step 1: Sorting bottom-left diagonals in non-increasing order
        for start_row in range(n):
            diagonal = []
            row, col = start_row, 0
            while row < n and col < n:
                diagonal.append(grid[row][col])
                row += 1
                col += 1
            diagonal.sort(reverse=True)
            row, col = start_row, 0
            for value in diagonal:
                grid[row][col] = value
                row += 1
                col += 1
        
        # Step 2: Sorting top-right diagonals in non-decreasing order
        for start_col in range(1, n):
            diagonal = []
            row, col = 0, start_col
            while row < n and col < n:
                diagonal.append(grid[row][col])
                row += 1
                col += 1
            diagonal.sort()
            row, col = 0, start_col
            for value in diagonal:
                grid[row][col] = value
                row += 1
                col += 1

        return grid
