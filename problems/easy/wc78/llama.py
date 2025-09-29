import math
from collections import Counter

class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        char_count = Counter(s)
        counts = sorted(char_count.values())
        d = len(char_count) - k
        if d <= 0:
            return 0
        return sum(counts[:d])

    def longestProductEquivalentSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_val = max(nums)
        spf = [i for i in range(max_val + 1)]
        for i in range(2, int(math.sqrt(max_val)) + 1):
            if spf[i] == i:
                for j in range(i * i, max_val + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        def prime_factors(n):
            factors = {}
            while n > 1:
                factor = spf[n]
                factors[factor] = factors.get(factor, 0) + 1
                n //= factor
            return factors

        n = len(nums)
        max_length = 0
        left = 0
        factors = {}

        for right in range(n):
            num_factors = prime_factors(nums[right])
            for factor, count in num_factors.items():
                factors[factor] = factors.get(factor, 0) + count

            while len(factors) > 1 and left <= right:
                num_factors = prime_factors(nums[left])
                for factor, count in num_factors.items():
                    factors[factor] -= count
                    if factors[factor] == 0:
                        del factors[factor]
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length
