class Solution(object):
    def maxContainers(self, n, w, maxWeight):
        """
        :type n: int
        :type w: int
        :type maxWeight: int
        :rtype: int
        """
        total_cells = n * n
        max_possible_by_weight = maxWeight // w
        return min(total_cells, max_possible_by_weight)
