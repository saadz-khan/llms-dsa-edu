class Solution(object):
    def smallestIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def sum_of_digits(n):
            """Calculate the sum of digits of a number."""
            return sum(int(digit) for digit in str(n))

        smallest_idx = float('inf')
        for i, num in enumerate(nums):
            if sum_of_digits(num) == i:
                smallest_idx = min(smallest_idx, i)
        
        return smallest_idx if smallest_idx != float('inf') else -1
