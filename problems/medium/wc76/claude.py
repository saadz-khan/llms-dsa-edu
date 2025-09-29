from collections import deque, defaultdict

class Solution(object):
    def minMoves(self, matrix):
        """
        :type matrix: List[str]
        :rtype: int
        """
        m, n = len(matrix), len(matrix[0])
        target = (m - 1, n - 1)
        
        # Find all portal locations
        portals = defaultdict(list)
        for i in range(m):
            for j in range(n):
                if 'A' <= matrix[i][j] <= 'Z':
                    portals[matrix[i][j]].append((i, j))
        
        # BFS
        queue = deque([(0, 0, 0)])  # (row, col, moves)
        visited = set([(0, 0)])  # (row, col)
        used_portals = set()  # Track used portal letters
        
        while queue:
            row, col, moves = queue.popleft()
            
            # Check if we've reached the destination
            if (row, col) == target:
                return moves
            
            # Try all four directions
            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                new_row, new_col = row + dr, col + dc
                
                if 0 <= new_row < m and 0 <= new_col < n and matrix[new_row][new_col] != '#':
                    if (new_row, new_col) not in visited:
                        visited.add((new_row, new_col))
                        queue.append((new_row, new_col, moves + 1))
                        
                        # If we land on a portal that hasn't been used yet
                        portal = matrix[new_row][new_col]
                        if 'A' <= portal <= 'Z' and portal not in used_portals:
                            used_portals.add(portal)
                            # Add all other instances of this portal to the queue
                            for pr, pc in portals[portal]:
                                if (pr, pc) != (new_row, new_col) and (pr, pc) not in visited:
                                    visited.add((pr, pc))
                                    queue.append((pr, pc, moves + 1))
        
        return -1  # Can't reach the destination