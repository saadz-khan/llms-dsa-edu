from collections import Counter

class Solution(object):
    def maxDifference(self, s):
        """
        :type s: str
        :rtype: int
        """
        # Count the frequency of each character in the string
        freq = Counter(s)

        # Initialize variables for max odd frequency and min even frequency
        max_odd = float('-inf')  # Start with negative infinity for odd frequencies
        min_even = float('inf')  # Start with positive infinity for even frequencies

        # Traverse through frequency map to find the required values
        for count in freq.values():
            if count % 2 == 0:
                min_even = min(min_even, count)  # Find the minimum even frequency
            else:
                max_odd = max(max_odd, count)  # Find the maximum odd frequency

        # Return the difference between the largest odd frequency and the smallest even frequency
        return max_odd - min_even
