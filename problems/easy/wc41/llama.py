class Solution(object):
    def maxDifference(self, s):
        """
        :type s: s: str
        :rtype: int
        """
        # Create a dictionary to store character frequencies
        freq_dict = {}
        
        # Iterate through the string to count character frequencies
        for char in s:
            if char in freq_dict:
                freq_dict[char] += 1
            else:
                freq_dict[char] = 1
        
        # Initialize variables to store maximum odd and minimum even frequencies
        max_odd = 0
        min_even = float('inf')
        
        # Iterate through the frequency dictionary
        for freq in freq_dict.values():
            # Update maximum odd frequency
            if freq % 2 != 0 and freq > max_odd:
                max_odd = freq
            # Update minimum even frequency
            elif freq % 2 == 0 and freq < min_even:
                min_even = freq
        
        # Return the difference between the maximum odd frequency and the minimum even frequency
        return max_odd - min_even
