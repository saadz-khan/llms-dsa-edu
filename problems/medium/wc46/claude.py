class Solution:
    def maxFreeTime(self, eventTime: int, startTime: list[int], endTime: list[int]) -> int:
        n = len(startTime)
        if n <= 1:
            return eventTime
            
        # Combine and sort all meetings
        meetings = sorted(zip(startTime, endTime))
        
        # Calculate the maximum free time without rescheduling
        max_free_time = 0
        
        # Check gap at the beginning
        max_free_time = max(max_free_time, meetings[0][0])
        
        # Check gaps between meetings
        for i in range(1, n):
            max_free_time = max(max_free_time, meetings[i][0] - meetings[i-1][1])
            
        # Check gap at the end
        max_free_time = max(max_free_time, eventTime - meetings[-1][1])
        
        # Create a sorted list of gaps
        gaps = []
        if meetings[0][0] > 0:
            gaps.append((0, meetings[0][0]))
            
        for i in range(1, n):
            if meetings[i][0] > meetings[i-1][1]:
                gaps.append((meetings[i-1][1], meetings[i][0]))
                
        if meetings[-1][1] < eventTime:
            gaps.append((meetings[-1][1], eventTime))
            
        # Sort gaps by size in descending order for early termination
        gaps.sort(key=lambda x: x[1] - x[0], reverse=True)
        
        # Try rescheduling each meeting
        for i in range(n):
            duration = meetings[i][1] - meetings[i][0]
            
            # Get the meetings before and after the current one
            prev_end = 0 if i == 0 else meetings[i-1][1]
            next_start = eventTime if i == n-1 else meetings[i+1][0]
            
            # Calculate the gap created by removing this meeting
            new_gap_size = next_start - prev_end
            
            # If removing this meeting creates a larger gap than current max, consider rescheduling
            if new_gap_size > max_free_time:
                # Try placing this meeting in each existing gap
                for gap_start, gap_end in gaps:
                    gap_size = gap_end - gap_start
                    
                    # Skip gaps that are too small
                    if gap_size < duration:
                        continue
                        
                    # Skip the gap adjacent to this meeting as it will be modified
                    if (prev_end == gap_start or next_start == gap_end):
                        continue
                    
                    # Calculate remaining size after placing meeting at start of gap
                    if gap_start + duration <= gap_end:
                        remaining = gap_size - duration
                        max_free_time = max(max_free_time, max(remaining, new_gap_size))
                        
                        # Early termination if we've found the optimal solution
                        if max_free_time >= new_gap_size:
                            break
                    
                    # No need to check placing at end of gap since it's symmetric
        
        return max_free_time