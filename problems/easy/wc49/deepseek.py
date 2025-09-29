class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        total_sum = sum(nums)
        prefix_sum = 0
        count = 0
        
        for i in range(len(nums) - 1):
            prefix_sum += nums[i]
            right_sum = total_sum - prefix_sum
            difference = prefix_sum - right_sum
            if difference % 2 == 0:
                count += 1
                
        return count
