class Solution(object):
    def transformArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # Step 1: Replace evens with 0 and odds with 1
        transformed = [0 if num % 2 == 0 else 1 for num in nums]
        
        # Step 2: Sort the modified array
        transformed.sort()
        
        return transformed
