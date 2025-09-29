class Solution(object):
    def minCuttingCost(self, n, m, k):
        """
        :type n: int
        :type m: int
        :type k: int
        :rtype: int
        """
        # Case 1: both logs fit
        if n <= k and m <= k:
            return 0

        # Case 2: only one log exceeds limit
        if n <= k:
            return m - 1  # cut m into (1, m-1)
        if m <= k:
            return n - 1  # cut n into (1, n-1)

        # Case 3: both logs exceed limit
        return min(n - 1, m - 1)  # cut either one into two, keep other as-is
