from typing import List

class Solution:
    def maxFreeTime(self, eventTime: int, startTime: List[int], endTime: List[int]) -> int:
        meetings = sorted(zip(startTime, endTime))
        max_free_time = 0
        gaps = []
        
        # Calculate the gaps between meetings
        for i in range(len(meetings) - 1):
            gap = meetings[i+1][0] - meetings[i][1]
            gaps.append((gap, meetings[i][1], meetings[i+1][0]))
        
        # Consider the gap between the start of the event and the first meeting
        if meetings[0][0] > 0:
            gaps.append((meetings[0][0], 0, meetings[0][0]))
        
        # Consider the gap between the last meeting and the end of the event
        if meetings[-1][1] < eventTime:
            gaps.append((eventTime - meetings[-1][1], meetings[-1][1], eventTime))
        
        # Find the maximum free time
        for gap, start, end in gaps:
            max_free_time = max(max_free_time, gap)
            for i in range(len(meetings)):
                if meetings[i][0] >= start and meetings[i][1] <= end:
                    rescheduled_gap = gap + (meetings[i][1] - meetings[i][0])
                    max_free_time = max(max_free_time, rescheduled_gap)
        
        return max_free_time
