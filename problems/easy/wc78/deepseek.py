class Solution(object):
    def longestProductEquivalentSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # Precomputed prime exponents for numbers 1-10 (primes: 2, 3, 5, 7)
        prime_exps = {
            1: [0, 0, 0, 0],
            2: [1, 0, 0, 0],
            3: [0, 1, 0, 0],
            4: [2, 0, 0, 0],
            5: [0, 0, 1, 0],
            6: [1, 1, 0, 0],
            7: [0, 0, 0, 1],
            8: [3, 0, 0, 0],
            9: [0, 2, 0, 0],
            10: [1, 0, 1, 0]
        }
        
        max_len = 0
        n = len(nums)
        
        for i in range(n):
            min_exp = [float('inf')] * 4
            max_exp = [0] * 4
            total_exp = [0] * 4
            
            for j in range(i, n):
                num = nums[j]
                exps = prime_exps[num]
                
                for k in range(4):
                    total_exp[k] += exps[k]
                    min_exp[k] = min(min_exp[k], exps[k])
                    max_exp[k] = max(max_exp[k], exps[k])
                
                # Check product equivalence condition
                valid = True
                for k in range(4):
                    if total_exp[k] != min_exp[k] + max_exp[k]:
                        valid = False
                        break
                
                if valid:
                    current_len = j - i + 1
                    if current_len > max_len:
                        max_len = current_len
        
        return max_len
