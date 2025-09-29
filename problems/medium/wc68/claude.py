from collections import deque

class Solution(object):
    def minMoves(self, classroom, energy):
        """
        :type classroom: List[str]
        :type energy: int
        :rtype: int
        """
        rows, cols = len(classroom), len(classroom[0])
        
        # Find starting position and litter positions
        start_pos = None
        litter_positions = []
        
        for r in range(rows):
            for c in range(cols):
                if classroom[r][c] == 'S':
                    start_pos = (r, c)
                elif classroom[r][c] == 'L':
                    litter_positions.append((r, c))
        
        if not litter_positions:
            return 0  # No litter to collect
        
        # Create a bitmap for tracking collected litter
        litter_map = {}
        for i, pos in enumerate(litter_positions):
            litter_map[pos] = 1 << i
        
        all_litter = (1 << len(litter_positions)) - 1
        
        # Use more efficient pruning to prevent state explosion
        # We only care about the best energy state for each (position, collected) combination
        best_energy = {}
        
        # BFS
        queue = deque([(start_pos[0], start_pos[1], energy, 0, 0)])  # (r, c, energy, collected_bitmap, moves)
        best_energy[(start_pos[0], start_pos[1], 0)] = energy  # (r, c, collected) -> max_energy
        
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        while queue:
            r, c, e, collected, moves = queue.popleft()
            
            # If current position has litter and it's not collected yet
            if classroom[r][c] == 'L':
                litter_bit = litter_map.get((r, c), 0)
                if litter_bit and not (collected & litter_bit):
                    new_collected = collected | litter_bit
                    
                    # If we've collected all litter, return moves
                    if new_collected == all_litter:
                        return moves
                    
                    # Update best energy for this state if needed
                    if (r, c, new_collected) not in best_energy or e > best_energy[(r, c, new_collected)]:
                        best_energy[(r, c, new_collected)] = e
                        queue.append((r, c, e, new_collected, moves))
                    continue
            
            # Reset energy if on reset area
            if classroom[r][c] == 'R':
                e = energy
            
            # Try all four directions
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                # Check if valid move
                if 0 <= nr < rows and 0 <= nc < cols and classroom[nr][nc] != 'X' and e > 0:
                    new_e = e - 1
                    
                    # Only proceed if this is a better energy state
                    if (nr, nc, collected) not in best_energy or new_e > best_energy[(nr, nc, collected)]:
                        best_energy[(nr, nc, collected)] = new_e
                        queue.append((nr, nc, new_e, collected, moves + 1))
        
        return -1  # Impossible to collect all litter