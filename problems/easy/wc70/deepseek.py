class Solution(object):
    def minCuttingCost(self, n, m, k):
        """
        :type n: int
        :type m: int
        :type k: int
        :rtype: int
        """
        # If both logs are within the truck's capacity, no cuts are needed
        if n <= k and m <= k:
            return 0
        # If only one log needs cutting, return the minimal cost for that cut
        if n <= k:  # Only m needs cutting
            return k * (m - k)
        if m <= k:  # Only n needs cutting
            return k * (n - k)
        # Both logs need cutting; return the sum of minimal costs for both
        return k * (n - k) + k * (m - k)
