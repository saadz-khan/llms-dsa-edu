class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        n = len(caption)
        
        # For strings shorter than 3, it's impossible to create a good caption
        if n < 3:
            return ""
        
        # Dynamic programming approach
        # dp[i] = min operations to convert caption[0:i]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        # prev[i] = (j, c) for backtracking
        prev = [None] * (n + 1)
        
        # Cache character costs
        char_costs = [[0] * 26 for _ in range(n)]
        for i in range(n):
            for c in range(26):
                char = chr(ord('a') + c)
                char_costs[i][c] = abs(ord(caption[i]) - ord(char))
        
        # Optimize: Use prefix sums for each character
        prefix_sums = [[0] * (n + 1) for _ in range(26)]
        for c in range(26):
            for i in range(n):
                prefix_sums[c][i + 1] = prefix_sums[c][i] + char_costs[i][c]
        
        # Main DP loop
        for i in range(3, n + 1):
            for j in range(max(0, i - 300), i - 2):  # Limit group length for performance
                if dp[j] == float('inf'):
                    continue
                
                for c in range(26):
                    # Use prefix sums for O(1) segment cost calculation
                    segment_cost = prefix_sums[c][i] - prefix_sums[c][j]
                    total_cost = dp[j] + segment_cost
                    
                    if total_cost < dp[i] or (total_cost == dp[i] and (prev[i] is None or c < prev[i][1])):
                        dp[i] = total_cost
                        prev[i] = (j, c)
        
        # If no solution exists
        if dp[n] == float('inf'):
            return ""
        
        # Reconstruct the solution
        result = []
        pos = n
        
        while pos > 0:
            j, c = prev[pos]
            char = chr(ord('a') + c)
            result.append(char * (pos - j))
            pos = j
        
        # Reverse and join
        result.reverse()
        return ''.join(result)