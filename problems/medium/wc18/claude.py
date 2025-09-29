class Solution(object):
    def longestPalindromicSubsequence(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        
        # Calculate the minimum distance between two characters
        # This is the minimum number of operations needed to transform one to the other
        def min_distance(a, b):
            # Convert chars to their positions (0-25)
            a_pos = ord(a) - ord('a')
            b_pos = ord(b) - ord('a')
            # Calculate the minimum cyclic distance
            return min((a_pos - b_pos) % 26, (b_pos - a_pos) % 26)
        
        # Initialize memoization cache
        memo = {}
        
        def dp(i, j, ops):
            # Base cases
            if i > j:
                return 0
            if i == j:
                return 1
            
            # Check if result is already in cache
            if (i, j, ops) in memo:
                return memo[(i, j, ops)]
            
            # Case 1: Skip the left character
            result = dp(i+1, j, ops)
            
            # Case 2: Skip the right character
            result = max(result, dp(i, j-1, ops))
            
            # Case 3: Include both characters if they match or can be made to match
            if s[i] == s[j]:
                result = max(result, 2 + dp(i+1, j-1, ops))
            elif ops > 0:
                # Calculate the minimum operations needed to make s[i] match s[j]
                cost = min_distance(s[i], s[j])
                if cost <= ops:
                    result = max(result, 2 + dp(i+1, j-1, ops-cost))
            
            memo[(i, j, ops)] = result
            return result
        
        return dp(0, n-1, k)