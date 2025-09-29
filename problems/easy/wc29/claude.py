class Solution(object):
    def hasSpecialSubstring(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        n = len(s)
        
        # If k is the entire string length, we need to check if all characters are the same
        if k == n:
            return len(set(s)) == 1
        
        # Check all possible substrings of length k
        for i in range(n - k + 1):
            # First check if all characters in the substring are the same
            if len(set(s[i:i+k])) == 1:
                # Check character before the substring (if it exists)
                before_valid = (i == 0) or (s[i-1] != s[i])
                
                # Check character after the substring (if it exists)
                after_valid = (i + k == n) or (s[i+k] != s[i])
                
                # If both conditions are met, return true
                if before_valid and after_valid:
                    return True
        
        return False