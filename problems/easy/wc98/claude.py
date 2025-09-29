class Solution(object):
    def minimumPairRemoval(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums) <= 1:
            return 0
        
        # If the array is already non-decreasing, return 0
        if all(nums[i] <= nums[i+1] for i in range(len(nums)-1)):
            return 0
        
        operations = 0
        nums_copy = nums[:]  # Create a copy to avoid modifying the original array
        
        while not all(nums_copy[i] <= nums_copy[i+1] for i in range(len(nums_copy)-1)):
            # Find the adjacent pair with the minimum sum
            min_sum = float('inf')
            min_index = -1
            
            for i in range(len(nums_copy)-1):
                curr_sum = nums_copy[i] + nums_copy[i+1]
                if curr_sum < min_sum:
                    min_sum = curr_sum
                    min_index = i
            
            # Replace the pair with their sum
            nums_copy = nums_copy[:min_index] + [min_sum] + nums_copy[min_index+2:]
            
            operations += 1
        
        return operations