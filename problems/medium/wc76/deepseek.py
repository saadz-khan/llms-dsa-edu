import collections

class Solution(object):
    def minMoves(self, matrix):
        """
        :type matrix: List[str]
        :rtype: int
        """
        m = len(matrix)
        n = len(matrix[0])
        
        # If destination is blocked
        if matrix[m-1][n-1] == '#':
            return -1
        
        # Precompute portal_map: letter -> list of (r, c)
        portal_map = {}
        for i in range(m):
            for j in range(n):
                cell = matrix[i][j]
                if cell != '.' and cell != '#':
                    if cell not in portal_map:
                        portal_map[cell] = []
                    portal_map[cell].append((i, j))
        
        # Initialize distance matrix and activated set
        INF = 10**9
        dist = [[INF] * n for _ in range(m)]
        activated = set()
        
        # BFS queue: (r, c, moves)
        q = collections.deque()
        dist[0][0] = 0
        q.append((0, 0, 0))
        
        while q:
            r, c, d = q.popleft()
            
            # Skip if we found a better distance to (r, c)
            if d != dist[r][c]:
                continue
                
            # Reached destination
            if r == m-1 and c == n-1:
                return d
                
            cell_val = matrix[r][c]
            # If current cell is an unused portal
            if cell_val != '.' and cell_val != '#' and cell_val not in activated:
                activated.add(cell_val)
                # Teleport to all other portals of the same letter
                for (x, y) in portal_map[cell_val]:
                    if x == r and y == c:
                        continue  # skip current portal
                    if d < dist[x][y]:
                        dist[x][y] = d
                        q.appendleft((x, y, d))  # Use appendleft to prioritize teleportation
            
            # Explore adjacent cells
            for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] != '#':
                    new_d = d + 1
                    if new_d < dist[nr][nc]:
                        dist[nr][nc] = new_d
                        q.append((nr, nc, new_d))
        
        return -1
