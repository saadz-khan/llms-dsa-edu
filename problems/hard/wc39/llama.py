class Solution(object):
    def countSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        res = 0
        
        # Initialize dp arrays
        dp_prev = [[0] * 10 for _ in range(10)]
        dp_curr = [[0] * 10 for _ in range(10)]
        
        # Initialize dp_prev for the first digit
        for i in range(1, 10):
            if int(s[0]) % i == 0:
                dp_prev[i][int(s[0]) % i] += 1
        
        # Iterate over the string
        for i in range(1, n):
            x = int(s[i])
            
            # Update dp_curr
            for j in range(1, 10):
                for k in range(10):
                    dp_curr[j][(k * 10 + x) % j] += dp_prev[j][k]
            
            # Update dp_prev for the current digit
            for j in range(1, 10):
                if x % j == 0:
                    dp_curr[j][x % j] += 1
            
            # Swap dp_prev and dp_curr
            dp_prev, dp_curr = dp_curr, dp_prev
            
            # Reset dp_curr
            for j in range(10):
                for k in range(10):
                    dp_curr[j][k] = 0
        
        # Calculate the result
        for i in range(1, 10):
            for j in range(10):
                if j == 0:
                    res += dp_prev[i][j] * (i - 1)
                else:
                    res += dp_prev[i][j]
        
        return res
