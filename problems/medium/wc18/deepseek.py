class Solution(object):
    def longestPalindromicSubsequence(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        if n == 0:
            return 0
        ord_s = [ord(c) - ord('a') for c in s]
        cost = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                a = ord_s[i]
                b = ord_s[j]
                diff = abs(a - b)
                cost[i][j] = min(diff, 26 - diff)
        
        # Initialize DP table
        dp = [[[0] * (k + 1) for _ in range(n)] for __ in range(n)]
        
        for i in range(n-1, -1, -1):
            for j in range(i, n):
                for kr in range(k + 1):
                    if i == j:
                        dp[i][j][kr] = 1
                    else:
                        if ord_s[i] == ord_s[j]:
                            if j == i + 1:
                                current_val = 2
                            else:
                                current_val = 2 + dp[i+1][j-1][kr]
                            dp[i][j][kr] = current_val
                        else:
                            # Option 1: exclude i or j
                            option1 = max(dp[i+1][j][kr], dp[i][j-1][kr])
                            # Option 2: include both and pay the cost
                            current_cost = cost[i][j]
                            option2 = 0
                            if kr >= current_cost:
                                new_kr = kr - current_cost
                                if j - i - 1 >= 1:
                                    inner = dp[i+1][j-1][new_kr]
                                else:
                                    inner = 0
                                option2 = 2 + inner
                            dp[i][j][kr] = max(option1, option2)
        return dp[0][n-1][k]