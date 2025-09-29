class Solution(object):
    def maxSubstringLength(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        n = len(s)
        first_occurrence = {char: idx for idx, char in enumerate(s)}
        last_occurrence = {char: idx for idx, char in enumerate(reversed(s))}
        
        max_substrings = 0
        visited = set()
        for i in range(n):
            if s[i] not in visited:
                start = first_occurrence[s[i]]
                end = last_occurrence[s[i]]
                chars_in_interval = set(s[start:end+1])
                if all(first_occurrence[char] >= start and last_occurrence[char] <= end for char in chars_in_interval):
                    max_substrings += 1
                    visited.update(chars_in_interval)
        
        return max_substrings >= k
