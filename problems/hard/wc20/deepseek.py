class Solution(object):
    def transformArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        count_even = sum(1 for num in nums if num % 2 == 0)
        return [0] * count_even + [1] * (len(nums) - count_even)
