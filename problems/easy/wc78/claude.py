class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        # Count frequency of each character
        char_count = {}
        for char in s:
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1
        
        # Convert frequencies to a list and sort
        counts = sorted(char_count.values())
        
        # Calculate d = number of distinct characters - k
        d = len(counts) - k
        
        # If d <= 0, we can keep all distinct characters
        if d <= 0:
            return 0
        
        # Otherwise, we need to delete the d least frequent characters
        return sum(counts[:d])