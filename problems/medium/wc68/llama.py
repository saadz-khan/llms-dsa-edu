from collections import deque

class Solution(object):
    def minMoves(self, classroom, energy):
        """
        :type classroom: List[str]
        :type energy: int
        :rtype: int
        """
        m, n = len(classroom), len(classroom[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        litter = []
        start = None

        # Find the start position and litter positions
        for i in range(m):
            for j in range(n):
                if classroom[i][j] == 'S':
                    start = (i, j)
                elif classroom[i][j] == 'L':
                    litter.append((i, j))

        # Calculate full mask
        full_mask = (1 << len(litter)) - 1

        # BFS queue initialization
        queue = deque([(start[0], start[1], 0, energy, 0)])
        best_energy = [[[-float('inf')] * (full_mask + 1) for _ in range(n)] for _ in range(m)]
        best_energy[start[0]][start[1]][0] = energy

        while queue:
            x, y, mask, curr_energy, moves = queue.popleft()

            # If all litter is collected, return moves
            if mask == full_mask:
                return moves

            # Explore neighbors
            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                # Check bounds and obstacle
                if 0 <= nx < m and 0 <= ny < n and classroom[nx][ny] != 'X':
                    new_energy = curr_energy - 1

                    # If energy is 0 and not on reset area, skip
                    if new_energy < 0 and classroom[nx][ny] != 'R':
                        continue

                    # Update energy if on reset area
                    if classroom[nx][ny] == 'R':
                        new_energy = energy

                    # Update mask if litter is collected
                    new_mask = mask
                    for i, (lx, ly) in enumerate(litter):
                        if nx == lx and ny == ly:
                            new_mask |= (1 << i)

                    # Skip if we've seen better energy for this state
                    if new_energy <= best_energy[nx][ny][new_mask]:
                        continue

                    # Check if it's possible to collect all litter with the current energy
                    if new_mask != full_mask and new_energy == 0 and classroom[nx][ny] != 'R':
                        continue

                    best_energy[nx][ny][new_mask] = new_energy
                    queue.append((nx, ny, new_mask, new_energy, moves + 1))

        # If queue is empty and no solution is found, return -1
        return -1
