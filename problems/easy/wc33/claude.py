class Solution(object):
    def sumOfGoodNumbers(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        good_sum = 0
        
        for i in range(n):
            is_good = True
            
            # Check if i-k exists and if nums[i] is greater than nums[i-k]
            if i - k >= 0 and nums[i] <= nums[i - k]:
                is_good = False
                
            # Check if i+k exists and if nums[i] is greater than nums[i+k]
            if i + k < n and nums[i] <= nums[i + k]:
                is_good = False
                
            # If nums[i] is good, add it to the sum
            if is_good:
                good_sum += nums[i]
                
        return good_sum