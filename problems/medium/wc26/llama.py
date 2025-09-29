class Solution(object):
    def maxSum(self, nums, k, m):
        """
        :type nums: List[int]
        :type k: int
        :type m: int
        :rtype: int
        """
        n = len(nums)
        prefix_sum = [0] * (n + 1)
        for i in range(n):
            prefix_sum[i + 1] = prefix_sum[i] + nums[i]


        dp = [[float('-inf')] * (n + 1) for _ in range(k + 1)]
        dp[0][0] = 0


        for i in range(1, k + 1):
            for j in range(m, n + 1):
                for l in range(m, min(j, m * i) + 1):
                    dp[i][j] = max(dp[i][j], dp[i - 1][j - l] + prefix_sum[j] - prefix_sum[j - l])


        return max(dp[k][j] for j in range(m * k, n + 1))