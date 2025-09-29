class Solution(object):
    def hasSpecialSubstring(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        for i in range(len(s) - k + 1):
            substring = s[i:i+k]
            if len(set(substring)) == 1:  # Check if all characters are the same
                if (i == 0 or s[i-1] != substring[0]) and (i+k == len(s) or s[i+k] != substring[0]):
                    return True
        return False
