class Solution(object):
    def canPartitionKSubstrings(self, s, k):
        # Step 1: Initialize first and last occurrence dictionaries
        first_occurrence = {}
        last_occurrence = {}
        
        for i, char in enumerate(s):
            if char not in first_occurrence:
                first_occurrence[char] = i
            last_occurrence[char] = i
        
        # Step 2: Create intervals based on the first and last occurrence of each character
        intervals = []
        for char in first_occurrence:
            intervals.append((first_occurrence[char], last_occurrence[char]))
        
        # Step 3: Sort intervals by their start positions
        intervals.sort()
        
        # Step 4: Find how many disjoint intervals we can form
        disjoint_substrings = 0
        current_end = -1
        
        for start, end in intervals:
            # If the current interval doesn't overlap with the previous one
            if start > current_end:
                disjoint_substrings += 1
                current_end = end
            
            # If we've found enough disjoint special substrings, return True
            if disjoint_substrings >= k:
                return True
        
        # If we couldn't form enough disjoint intervals, return False
        return disjoint_substrings >= k
