import heapq

class Solution(object):
    def minMoves(self, classroom, energy):
        m, n = len(classroom), len(classroom[0])
        litter_positions = {}
        start = None

        litter_idx = 0
        for i in range(m):
            for j in range(n):
                if classroom[i][j] == 'S':
                    start = (i, j)
                elif classroom[i][j] == 'L':
                    litter_positions[(i, j)] = litter_idx
                    litter_idx += 1

        target_mask = (1 << len(litter_positions)) - 1

        # Min-heap: prioritize fewer moves and higher remaining energy
        heap = [(0, -energy, start[0], start[1], 0)]  # (moves, -energy, x, y, litter_mask)
        visited = {}

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while heap:
            moves, neg_e, x, y, mask = heapq.heappop(heap)
            e = -neg_e

            if mask == target_mask:
                return moves

            key = (x, y, mask)
            if key in visited and visited[key] >= e:
                continue
            visited[key] = e

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < m and 0 <= ny < n):
                    continue
                if classroom[nx][ny] == 'X':
                    continue

                ne = e - 1
                if ne < 0:
                    continue

                if classroom[nx][ny] == 'R' and ne < energy:
                    ne = energy

                nmask = mask
                if (nx, ny) in litter_positions:
                    nmask |= (1 << litter_positions[(nx, ny)])

                heapq.heappush(heap, (moves + 1, -ne, nx, ny, nmask))

        return -1
