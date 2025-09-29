from typing import List


class Solution:
    def maxFreeTime(self, eventTime: int, k: int, startTime: List[int], endTime: List[int]) -> int:
        n = len(startTime)
        if n == 0:
            return eventTime
        
        # Calculate all gaps: before first meeting, between meetings, and after last meeting
        gaps = []
        gaps.append(startTime[0] - 0)  # Gap before first meeting
        for i in range(1, n):
            gaps.append(startTime[i] - endTime[i-1])  # Gaps between meetings
        gaps.append(eventTime - endTime[-1])  # Gap after last meeting
        
        # If we can move all meetings, the max free time is the entire event time minus total meeting time
        if k >= n:
            total_meeting_time = sum(endTime[i] - startTime[i] for i in range(n))
            return eventTime - total_meeting_time
        
        # We need to find the maximum sum of (k+1) consecutive gaps
        # Using sliding window to find the maximum sum of a window of size (k+1)
        max_sum = current_sum = sum(gaps[:k+1])
        for i in range(k+1, len(gaps)):
            current_sum += gaps[i] - gaps[i - (k+1)]
            max_sum = max(max_sum, current_sum)
        
        return max_sum
