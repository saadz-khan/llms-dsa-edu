class Solution:
    def maxFreeTime(self, eventTime: int, startTime: List[int], endTime: List[int]) -> int:
        n = len(startTime)
        
        # Step 1: Calculate initial free times between the meetings
        free_times = []
        
        # Free time before the first meeting
        free_times.append(startTime[0])
        
        # Free time between consecutive meetings
        for i in range(1, n):
            free_times.append(startTime[i] - endTime[i - 1])
        
        # Free time after the last meeting
        free_times.append(eventTime - endTime[-1])
        
        # Step 2: Try to reschedule a meeting to maximize free time
        max_free_time = max(free_times)
        
        # Step 3: Evaluate each possible meeting shift
        for i in range(n):
            # Duration of the i-th meeting
            duration = endTime[i] - startTime[i]
            
            # Try moving the i-th meeting to the left (start it right after the previous meeting)
            if i > 0:  # If there's a previous meeting
                new_start = endTime[i - 1]
                new_end = new_start + duration
                if new_end <= startTime[i]:
                    max_free_time = max(max_free_time, startTime[i] - new_end)
            
            # Try moving the i-th meeting to the right (start it just before the next meeting)
            if i < n - 1:  # If there's a next meeting
                new_end = startTime[i + 1]
                new_start = new_end - duration
                if new_start >= endTime[i]:
                    max_free_time = max(max_free_time, new_start - endTime[i])
        
        return max_free_time
