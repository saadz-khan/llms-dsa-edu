from collections import Counter

class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = Counter(s)
        
        if len(freq) <= k:
            return 0  # No deletions needed
        
        # Get a list of frequencies and sort by ascending order
        freq_list = sorted(freq.values())
        
        # To remove characters, remove the ones with smallest frequencies first
        deletions = 0
        remove_count = len(freq_list) - k
        
        for i in range(remove_count):
            deletions += freq_list[i]
        
        return deletions
