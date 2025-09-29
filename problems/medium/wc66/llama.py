import math

class Solution(object):
    def checkEqualPartitions(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: bool
        """
        product = 1
        for num in nums:
            product *= num
        
        if product % (target * target) != 0:
            return False
        
        target_log = 0
        num_logs = []
        for num in nums:
            num_logs.append(math.log(num))
            target_log += math.log(num)
        
        target_log /= 2
        
        # Sort the logs in descending order
        num_logs.sort(reverse=True)
        
        # Use bit manipulation to generate all possible subsets
        n = len(nums)
        tolerance = 1e-9
        for mask in range(1, (1 << n) - 1):
            subset_log = 0
            for i in range(n):
                if (mask & (1 << i)):
                    subset_log += num_logs[i]
            
            if abs(subset_log - target_log) < tolerance:
                return True
        
        return False
