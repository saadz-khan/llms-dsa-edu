class Solution(object):
    def minCuttingCost(self, n, m, k):
        """
        :type n: int
        :type m: int
        :type k: int
        :rtype: int
        """
        def calculate_cutting_cost(length):
            if length <= k:
                return 0
            else:
                return (length - k) * k

        # Calculate the cost for each log
        cost_n = calculate_cutting_cost(n)
        cost_m = calculate_cutting_cost(m)

        # Return the total cost
        return cost_n + cost_m
