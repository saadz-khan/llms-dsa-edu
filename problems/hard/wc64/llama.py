class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        log_n = 0
        while (1 << log_n) <= n:
            log_n += 1
        
        sp = [[[0, 0] for _ in range(n)] for _ in range(log_n)]
        
        # Initialize sparse table for subarrays of length 1
        for i in range(n):
            sp[0][i] = [nums[i], 0]
        
        # Build sparse table
        for e in range(1, log_n):
            for i in range(n - (1 << e) + 1):
                last_element, operations = sp[e - 1][i]
                next_last_element, next_operations = sp[e - 1][i + (1 << (e - 1))]
                operations_needed = max(0, last_element - next_last_element)
                sp[e][i] = [next_last_element + operations_needed, operations + next_operations + operations_needed]
        
        # Count non-decreasing subarrays
        count = 0
        for length in range(1, n + 1):
            for i in range(n - length + 1):
                operations = self.query(sp, nums, i, length, log_n)
                if operations <= k:
                    count += 1
        
        return count
    
    def query(self, sp, nums, i, length, log_n):
        if length == 1:
            return 0
        
        e = 0
        while (1 << (e + 1)) <= length:
            e += 1
        
        if length == (1 << e):
            return sp[e][i][1]
        
        left_operations = sp[e][i][1]
        right_operations = self.query(sp, nums, i + (1 << e), length - (1 << e), log_n)
        left_last_element = sp[e][i][0]
        right_first_element = nums[i + (1 << e)] if length - (1 << e) == 1 else sp[e][i + (1 << e)][0]
        operations_needed = max(0, left_last_element - right_first_element)
        
        return left_operations + right_operations + operations_needed
