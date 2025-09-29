class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        if not caption:
            return ""
        
        n = len(caption)
        if n < 3:
            return ""
        
        # Precompute the cost to change each character to every other character
        cost = [[0] * 26 for _ in range(n)]
        for i in range(n):
            current = ord(caption[i]) - ord('a')
            for target in range(26):
                cost[i][target] = abs(current - target)
        
        # DP table: dp[i][j][k] represents the minimal cost to make the first i characters good,
        # where the last group is of character j and has length k (1 <= k <= 3)
        # Initialize with infinity
        INF = float('inf')
        dp = [[[INF] * 4 for _ in range(26)] for _ in range(n + 1)]
        # Base case: empty string
        for c in range(26):
            dp[0][c][0] = 0
        
        for i in range(1, n + 1):
            for prev_char in range(26):
                for prev_len in range(4):
                    if dp[i - 1][prev_char][prev_len] == INF:
                        continue
                    for curr_char in range(26):
                        curr_cost = dp[i - 1][prev_char][prev_len] + cost[i - 1][curr_char]
                        if curr_char == prev_char:
                            new_len = prev_len + 1
                            if new_len <= 3:
                                if curr_cost < dp[i][curr_char][new_len]:
                                    dp[i][curr_char][new_len] = curr_cost
                        else:
                            if prev_len >= 3 or prev_len == 0:
                                if curr_cost < dp[i][curr_char][1]:
                                    dp[i][curr_char][1] = curr_cost
        
        # Find the minimal cost to form a good caption
        min_cost = INF
        best_char = -1
        for c in range(26):
            for l in [3]:
                if dp[n][c][l] < min_cost or (dp[n][c][l] == min_cost and c < best_char):
                    min_cost = dp[n][c][l]
                    best_char = c
        
        if min_cost == INF:
            return ""
        
        # Reconstruct the result
        result = []
        i = n
        curr_char = best_char
        curr_len = 3
        while i > 0:
            found = False
            for prev_char in range(26):
                for prev_len in range(4):
                    if curr_char == prev_char:
                        if curr_len - 1 == prev_len and dp[i - 1][prev_char][prev_len] + cost[i - 1][curr_char] == dp[i][curr_char][curr_len]:
                            result.append(chr(curr_char + ord('a')))
                            i -= 1
                            curr_len -= 1
                            found = True
                            break
                    else:
                        if prev_len >= 3 or prev_len == 0:
                            if curr_len == 1 and dp[i - 1][prev_char][prev_len] + cost[i - 1][curr_char] == dp[i][curr_char][curr_len]:
                                result.append(chr(curr_char + ord('a')))
                                i -= 1
                                curr_char = prev_char
                                curr_len = prev_len
                                found = True
                                break
                if found:
                    break
        
        return ''.join(reversed(result))
