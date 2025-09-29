from collections import deque, defaultdict

class Solution(object):
    def minMoves(self, matrix):
        """
        :type matrix: List[str]
        :rtype: int
        """
        m, n = len(matrix), len(matrix[0])
        visited = [[False] * n for _ in range(m)]
        portal_map = defaultdict(list)
        portal_used = set()

        # Build portal letter → list of positions
        for i in range(m):
            for j in range(n):
                ch = matrix[i][j]
                if 'A' <= ch <= 'Z':
                    portal_map[ch].append((i, j))

        queue = deque()
        queue.append((0, 0, 0))  # row, col, steps
        visited[0][0] = True

        while queue:
            x, y, steps = queue.popleft()

            if x == m - 1 and y == n - 1:
                return steps

            # 4 directions
            for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n and not visited[nx][ny]:
                    if matrix[nx][ny] != '#':
                        visited[nx][ny] = True
                        queue.append((nx, ny, steps + 1))

            # Teleport to all other same-letter portals if not yet used
            ch = matrix[x][y]
            if 'A' <= ch <= 'Z' and ch not in portal_used:
                for px, py in portal_map[ch]:
                    if not visited[px][py]:
                        visited[px][py] = True
                        queue.append((px, py, steps + 1))  # teleport is instant but still costs 1 step
                portal_used.add(ch)

        return -1
