class Solution(object):
    def maxProduct(self, n):
        """
        :type n: int
        :rtype: int
        """
        max1 = -1  # Largest digit
        max2 = -1  # Second largest digit
        for char in str(n):
            d = int(char)
            if d > max1:
                max2 = max1
                max1 = d
            elif d > max2:
                max2 = d
        return max1 * max2
