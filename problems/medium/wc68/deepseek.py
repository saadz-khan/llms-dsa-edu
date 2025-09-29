from collections import deque

class Solution(object):
    def minMoves(self, classroom, energy):
        rows = len(classroom)
        cols = len(classroom[0])
        start_r, start_c = -1, -1
        litters = []
        for r in range(rows):
            for c in range(cols):
                cell = classroom[r][c]
                if cell == 'S':
                    start_r, start_c = r, c
                elif cell == 'L':
                    litters.append((r, c))
        k = len(litters)
        if k == 0:
            return 0
        
        litter_index = {}
        for idx, (r, c) in enumerate(litters):
            litter_index[(r, c)] = idx
        
        total_mask = 1 << k
        goal_mask = total_mask - 1
        
        bestEnergy = [[[-1] * total_mask for _ in range(cols)] for _ in range(rows)]
        
        queue = deque()
        queue.append((start_r, start_c, 0, energy, 0))
        bestEnergy[start_r][start_c][0] = energy
        
        while queue:
            r, c, mask, e, steps = queue.popleft()
            
            if mask == goal_mask:
                return steps
                
            if e == 0:
                continue
                
            for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
                nr = r + dr
                nc = c + dc
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue
                if classroom[nr][nc] == 'X':
                    continue
                    
                new_e = e - 1
                new_mask = mask
                if classroom[nr][nc] == 'R':
                    new_e = energy
                elif classroom[nr][nc] == 'L':
                    if (nr, nc) in litter_index:
                        idx = litter_index[(nr, nc)]
                        if not (mask & (1 << idx)):
                            new_mask = mask | (1 << idx)
                
                if new_e >= 0:
                    if new_e > bestEnergy[nr][nc][new_mask]:
                        bestEnergy[nr][nc][new_mask] = new_e
                        queue.append((nr, nc, new_mask, new_e, steps + 1))
                    
        return -1
