class Solution(object):
    def resultArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        res = [0] * k
        n = len(nums)
        suf = [1] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = suf[i + 1] * nums[i] % k
        
        mul = 1
        for i in range(n + 1):
            res[mul * suf[i] % k] += 1
            if i < n:
                mul = mul * nums[i] % k
        
        return res
