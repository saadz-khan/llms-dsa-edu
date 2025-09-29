class Solution(object):
    def resultArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        n = len(nums)
        total = [0] * k
        prev = [0] * k
        
        for i in range(n):
            cur = [0] * k
            r0 = nums[i] % k
            cur[r0] += 1
            
            for r in range(k):
                if prev[r] > 0:
                    new_r = (r * nums[i]) % k
                    cur[new_r] += prev[r]
            
            for idx in range(k):
                total[idx] += cur[idx]
            
            prev = cur
        
        return total
