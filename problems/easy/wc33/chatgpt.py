class Solution(object):
    def sumOfGoodNumbers(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        total_sum = 0
        
        for i in range(n):
            left_idx = i - k
            right_idx = i + k
            
            left_val = nums[left_idx] if 0 <= left_idx < n else float('-inf')
            right_val = nums[right_idx] if 0 <= right_idx < n else float('-inf')

            if nums[i] > left_val and nums[i] > right_val:
                total_sum += nums[i]
        
        return total_sum
