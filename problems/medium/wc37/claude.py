class Solution(object):
    def sortMatrix(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[List[int]]
        """
        n = len(grid)
        
        # Step 1: Extract all diagonals
        diagonals = {}
        
        # Extract bottom-left triangle (including main diagonal)
        for start_row in range(n):
            diagonal = []
            r, c = start_row, 0
            while r < n and c < n:
                diagonal.append(grid[r][c])
                r += 1
                c += 1
            diagonals[(start_row, 0)] = diagonal
        
        # Extract top-right triangle (excluding main diagonal)
        for start_col in range(1, n):
            diagonal = []
            r, c = 0, start_col
            while r < n and c < n:
                diagonal.append(grid[r][c])
                r += 1
                c += 1
            diagonals[(0, start_col)] = diagonal
        
        # Step 2: Sort the diagonals according to the rules
        for start in diagonals:
            if start[0] > 0 or start == (0, 0):  # Bottom-left triangle (including main diagonal)
                diagonals[start].sort(reverse=True)  # Non-increasing order
            else:  # Top-right triangle
                diagonals[start].sort()  # Non-decreasing order
        
        # Step 3: Place the sorted diagonals back into the grid
        result = [[0 for _ in range(n)] for _ in range(n)]
        
        # Fill bottom-left triangle (including main diagonal)
        for start_row in range(n):
            diagonal = diagonals[(start_row, 0)]
            r, c = start_row, 0
            idx = 0
            while r < n and c < n:
                result[r][c] = diagonal[idx]
                r += 1
                c += 1
                idx += 1
        
        # Fill top-right triangle (excluding main diagonal)
        for start_col in range(1, n):
            diagonal = diagonals[(0, start_col)]
            r, c = 0, start_col
            idx = 0
            while r < n and c < n:
                result[r][c] = diagonal[idx]
                r += 1
                c += 1
                idx += 1
        
        return result