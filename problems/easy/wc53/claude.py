class Solution:
    def subarraySum(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = 0
        
        for i in range(n):
            # Calculate the start index of the subarray for current index i
            start = max(0, i - nums[i])
            
            # Sum all elements in the subarray from start to i
            subarray_sum = sum(nums[start:i+1])
            
            # Add to the total sum
            total_sum += subarray_sum
            
        return total_sum