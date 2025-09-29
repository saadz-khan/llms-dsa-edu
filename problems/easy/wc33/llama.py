class Solution(object):
    def sumOfGoodNumbers(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        good_sum = 0
        
        # Iterate over the array, considering each element as a potential good number
        for i in range(n):
            is_good = True
            
            # Check the left neighbor (if it exists)
            if i - k >= 0 and nums[i] <= nums[i - k]:
                is_good = False
            
            # Check the right neighbor (if it exists)
            if i + k < n and nums[i] <= nums[i + k]:
                is_good = False
            
            # If the number is good, add it to the sum
            if is_good:
                good_sum += nums[i]
        
        return good_sum
