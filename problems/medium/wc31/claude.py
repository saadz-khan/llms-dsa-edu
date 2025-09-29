class Solution(object):
    def maxSubstringLength(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        if k == 0:
            return True
            
        n = len(s)
        
        # Find first and last occurrences of each character
        first_occurrence = {}
        last_occurrence = {}
        
        for i in range(n):
            char = s[i]
            if char not in first_occurrence:
                first_occurrence[char] = i
            last_occurrence[char] = i
        
        # Find the smallest special substring containing each character
        special_intervals = []
        
        for i in range(n):
            char = s[i]
            
            # If this is not the first occurrence of this character, skip it
            if i > first_occurrence[char]:
                continue
                
            # Start with the interval [first_occurrence, last_occurrence] for this character
            start = first_occurrence[char]
            end = last_occurrence[char]
            
            # Expand the interval to include all characters within it
            expanded = True
            while expanded:
                expanded = False
                
                # Check each character in the current interval
                for j in range(start, end + 1):
                    curr_char = s[j]
                    
                    # If any occurrence of this character is outside our interval, expand
                    if first_occurrence[curr_char] < start:
                        start = first_occurrence[curr_char]
                        expanded = True
                    if last_occurrence[curr_char] > end:
                        end = last_occurrence[curr_char]
                        expanded = True
            
            # If the interval is not the entire string, it's a special substring
            if end - start + 1 < n:
                special_intervals.append((start, end))
        
        # Sort intervals by end position for greedy selection
        special_intervals.sort(key=lambda x: x[1])
        
        # Greedily select non-overlapping intervals
        count = 0
        last_end = -1
        
        for start, end in special_intervals:
            if start > last_end:  # No overlap with previously selected interval
                count += 1
                last_end = end
                if count >= k:
                    return True
        
        return False