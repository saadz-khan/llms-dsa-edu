class Solution(object):
    def sortMatrix(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[List[int]]
        """
        n = len(grid)
        d = {}  # dictionary to store values in each diagonal
        
        # store values in each diagonal
        for i in range(n):
            for j in range(n):
                if i + j in d:
                    d[i + j].append(grid[i][j])
                else:
                    d[i + j] = [grid[i][j]]
        
        # sort values in each diagonal
        for key in d:
            if key < n:  # for bottom-left triangle
                d[key].sort(reverse=True)
            else:  # for top-right triangle
                d[key].sort()
        
        # replace values in the matrix
        for i in range(n):
            for j in range(n):
                if i <= j:  # for bottom-left triangle
                    grid[i][j] = d[i + j].pop(0)
                else:  # for top-right triangle
                    grid[i][j] = d[i + j].pop()
        
        return grid
