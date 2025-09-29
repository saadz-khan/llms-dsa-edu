class Solution(object):
    def longestPalindromicSubsequence(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        
        # Helper function to compute the minimum cyclic distance between two characters
        def dist(c1, c2):
            return min(abs(ord(c1) - ord(c2)), 26 - abs(ord(c1) - ord(c2)))
        
        # DP table, dp[i][j][k] means longest palindromic subsequence in s[i..j] with at most k operations
        dp = [[[0] * (k + 1) for _ in range(n)] for _ in range(n)]
        
        # Base case: single character subsequence is always a palindrome of length 1
        for i in range(n):
            for j in range(k + 1):
                dp[i][i][j] = 1
        
        # Fill the DP table
        for length in range(2, n + 1):  # length of the substring
            for i in range(n - length + 1):
                j = i + length - 1
                for rem_ops in range(k + 1):
                    if s[i] == s[j]:
                        dp[i][j][rem_ops] = dp[i + 1][j - 1][rem_ops] + 2
                    else:
                        # Case 1: Do not use operations, just check the subsequences
                        dp[i][j][rem_ops] = max(dp[i + 1][j][rem_ops], dp[i][j - 1][rem_ops])
                        # Case 2: Use operation if we can transform s[i] to s[j] within the remaining operations
                        cost = dist(s[i], s[j])
                        if cost <= rem_ops:
                            dp[i][j][rem_ops] = max(dp[i][j][rem_ops], dp[i + 1][j - 1][rem_ops - cost] + 2)
        
        return dp[0][n - 1][k]

# Example usage:
s = "abced"
k = 2
solution = Solution()
print(solution.longestPalindromicSubsequence(s, k))  # Output: 3
