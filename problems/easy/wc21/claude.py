class Solution(object):
    def transformArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # Step 1 & 2: Replace even numbers with 0 and odd numbers with 1
        for i in range(len(nums)):
            nums[i] = 1 if nums[i] % 2 == 1 else 0
        
        # Step 3: Sort in non-decreasing order
        nums.sort()
        
        return nums