from collections import deque, defaultdict

class Solution(object):
    def minMoves(self, matrix):
        m, n = len(matrix), len(matrix[0])
        portals = defaultdict(list)
        visited = set()
        
        for i in range(m):
            for j in range(n):
                if matrix[i][j].isalpha():
                    portals[matrix[i][j]].append((i, j))
        
        queue = deque([(0, 0, 0)])  # (x, y, moves)
        visited.add((0, 0))
        
        while queue:
            x, y, moves = queue.popleft()
            
            if (x, y) == (m - 1, n - 1):
                return moves
            
            # Teleport to other portal cells with the same letter
            if matrix[x][y].isalpha():
                for px, py in portals[matrix[x][y]]:
                    if (px, py) not in visited:
                        queue.append((px, py, moves))
                        visited.add((px, py))
                # Mark all portal cells with the same letter as visited
                for px, py in portals[matrix[x][y]]:
                    visited.add((px, py))
            
            # Explore adjacent cells
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n and matrix[nx][ny] != '#' and (nx, ny) not in visited:
                    queue.append((nx, ny, moves + 1))
                    visited.add((nx, ny))
        
        return -1
