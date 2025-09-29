class Solution(object):
    def maxProduct(self, n):
        """
        :type n: int
        :rtype: int
        """
        # Convert the integer to a string to easily extract digits
        digits = [int(d) for d in str(n)]
        
        # Find the two largest digits
        max1 = max2 = 0
        for digit in digits:
            if digit > max1:
                max2 = max1
                max1 = digit
            elif digit > max2:
                max2 = digit
        
        # Return the product of the two largest digits
        return max1 * max2
