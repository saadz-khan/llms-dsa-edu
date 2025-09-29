class Solution(object):
    def maxDifference(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        result = -1
        
        # Try all possible substrings with length >= k
        for start in range(n - k + 1):
            # Initialize frequency counter for initial window of size k
            freq = [0] * 5
            
            for i in range(start, start + k):
                digit = int(s[i])
                freq[digit] += 1
            
            # Check all pairs where a has odd frequency and b has even frequency
            result = max(result, self._check_valid_pairs(freq))
            
            # Extend window one character at a time
            for end in range(start + k, n):
                digit = int(s[end])
                freq[digit] += 1
                
                # Check all valid pairs in the new window
                result = max(result, self._check_valid_pairs(freq))
        
        return result
    
    def _check_valid_pairs(self, freq):
        """Helper function to find maximum difference between valid pairs"""
        max_diff = -1
        
        for a in range(5):  # Character a with odd frequency
            if freq[a] % 2 == 1 and freq[a] > 0:
                for b in range(5):  # Character b with even frequency
                    if a != b and freq[b] % 2 == 0 and freq[b] > 0:
                        diff = freq[a] - freq[b]
                        max_diff = max(max_diff, diff)
        
        return max_diff