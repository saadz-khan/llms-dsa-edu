class Solution:
    def countPartitions(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        
        # Early exit if the total sum is odd, because the difference will never be even
        if total_sum % 2 != 0:
            return 0
        
        left_sum = 0
        count = 0
        
        # Iterate through the array to check partitions
        for i in range(n - 1):  # i is the partition index, i goes from 0 to n-2
            left_sum += nums[i]  # Update the sum of the left part
            right_sum = total_sum - left_sum  # Sum of the right part is the total sum minus left sum
            if abs(left_sum - right_sum) % 2 == 0:  # Check if the difference is even
                count += 1
        
        return count
