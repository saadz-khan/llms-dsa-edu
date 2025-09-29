class Solution(object):
    def maximumCount(self, nums, queries):
        """
        :type nums: List[int]
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        # Preprocess all primes up to max possible value using Sieve of Eratosthenes
        max_possible_value = 10**5
        is_prime = [True] * (max_possible_value + 1)
        is_prime[0] = is_prime[1] = False
        
        for i in range(2, int(max_possible_value**0.5) + 1):
            if is_prime[i]:
                for j in range(i*i, max_possible_value + 1, i):
                    is_prime[j] = False
        
        n = len(nums)
        results = []
        
        # Working copy of the array
        current_nums = list(nums)
        
        for idx, val in queries:
            # Update the array
            current_nums[idx] = val
            
            # For each prime, find its first and last occurrence
            first_occ = {}
            last_occ = {}
            
            for i, num in enumerate(current_nums):
                if is_prime[num]:
                    if num not in first_occ:
                        first_occ[num] = i
                    last_occ[num] = i
            
            # Calculate optimal split
            max_sum = 0
            
            for k in range(1, n):
                prefix_primes = 0
                suffix_primes = 0
                
                for prime in first_occ:
                    # Prime is in prefix if its first occurrence is before k
                    if first_occ[prime] < k:
                        prefix_primes += 1
                    
                    # Prime is in suffix if its last occurrence is at or after k
                    if last_occ[prime] >= k:
                        suffix_primes += 1
                
                max_sum = max(max_sum, prefix_primes + suffix_primes)
            
            results.append(max_sum)
        
        return results