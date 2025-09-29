from collections import Counter

class Solution(object):
    def maxProduct(self, n):
        """
        :type n: int
        :rtype: int
        """
        digits = [int(d) for d in str(n)]
        freq = Counter(digits)
        max_product = 0

        # Check all unique digit pairs (including d*d if d occurs at least twice)
        unique_digits = list(freq.keys())
        for i in range(len(unique_digits)):
            for j in range(i, len(unique_digits)):
                d1, d2 = unique_digits[i], unique_digits[j]
                if d1 == d2:
                    if freq[d1] >= 2:
                        max_product = max(max_product, d1 * d1)
                else:
                    max_product = max(max_product, d1 * d2)
        return max_product
