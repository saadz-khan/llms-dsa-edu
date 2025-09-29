class Solution(object):
    def maxDifference(self, s):
        """
        :type s: str
        :rtype: int
        """
        # Dictionary to store character frequencies
        char_freq = {}
        
        # Count the frequency of each character in the string
        for char in s:
            char_freq[char] = char_freq.get(char, 0) + 1
        
        # Initialize variables to track maximum odd and minimum even frequencies
        max_odd = float('-inf')
        min_even = float('inf')
        
        # Find max odd frequency and min even frequency
        for freq in char_freq.values():
            if freq % 2 == 1:  # Odd frequency
                max_odd = max(max_odd, freq)
            else:  # Even frequency
                min_even = min(min_even, freq)
        
        # Calculate the maximum difference
        return max_odd - min_even