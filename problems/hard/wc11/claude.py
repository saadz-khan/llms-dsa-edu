class Solution(object):
    def longestCommonPrefix(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[int]
        """
        n = len(words)
        answer = []
        
        # Early return if there are not enough strings after removal
        if n < k + 1:
            return [0] * n
        
        # Helper function to find the longest common prefix between two strings
        def lcp(s1, s2):
            i = 0
            while i < len(s1) and i < len(s2) and s1[i] == s2[i]:
                i += 1
            return i
        
        # For each index i, remove that element and find LCP among k strings
        for i in range(n):
            # Create the remaining array after removing the ith element
            remaining = words[:i] + words[i+1:]
            
            # If the remaining array has fewer than k strings, the answer is 0
            if len(remaining) < k:
                answer.append(0)
                continue
                
            # For each pair of strings, calculate their LCP
            max_prefix_len = 0
            for j in range(len(remaining)):
                for l in range(j + 1, len(remaining)):
                    # Calculate LCP between these two strings
                    prefix_len = lcp(remaining[j], remaining[l])
                    
                    # Check if this prefix appears in at least k strings
                    if prefix_len > 0:
                        # Count how many strings in remaining have this prefix
                        count = 0
                        prefix = remaining[j][:prefix_len]
                        for string in remaining:
                            if string.startswith(prefix):
                                count += 1
                                # If we found k strings, we can stop counting
                                if count >= k:
                                    max_prefix_len = max(max_prefix_len, prefix_len)
                                    break
            
            answer.append(max_prefix_len)
        
        return answer