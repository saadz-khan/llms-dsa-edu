class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        n = len(caption)
        dp = [[''] * 26 for _ in range(n)]

        for j in range(26):
            dp[0][j] = chr(ord('a') + j)

        for i in range(1, n):
            for j in range(26):
                char = chr(ord('a') + j)
                min_str = ''
                for k in range(26):
                    prev_char = chr(ord('a') + k)
                    if dp[i - 1][k] != '':
                        if char == prev_char:
                            if len(dp[i - 1][k]) >= 2 and dp[i - 1][k][-1] == dp[i - 1][k][-2] == char:
                                new_str = dp[i - 1][k] + char
                            else:
                                new_str = dp[i - 1][k] + char * (3 - (len(dp[i - 1][k]) % 3))
                        else:
                            new_str = dp[i - 1][k] + char * 3
                        if min_str == '' or new_str < min_str:
                            min_str = new_str
                dp[i][j] = min_str

        min_str = ''
        for j in range(26):
            if dp[n - 1][j] != '':
                if min_str == '' or dp[n - 1][j] < min_str:
                    min_str = dp[n - 1][j]

        return min_str
