class Solution(object):
    def resultArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        n = len(nums)
        # dp[i][r] = count of subarrays ending at index i with product % k = r
        dp = [[0] * k for _ in range(n)]
        
        # Initialize for the first element
        dp[0][nums[0] % k] = 1
        
        # Fill dp table for the rest of the elements
        for i in range(1, n):
            # Single element subarray
            dp[i][nums[i] % k] = 1
            
            # Extend from previous index
            for r in range(k):
                new_r = (r * nums[i]) % k
                dp[i][new_r] += dp[i-1][r]
        
        # Sum up counts for each remainder
        result = [0] * k
        for i in range(n):
            for r in range(k):
                result[r] += dp[i][r]
        
        return result