class Solution(object):
    def shortestMatchingSubstring(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: int
        """
        parts = p.split('*')
        prefix, middle, suffix = parts[0], parts[1], parts[2]
        min_length = float('inf')

        for i in range(len(s)):
            for j in range(i + len(prefix), len(s) + 1):
                substring = s[i:j]
                if substring.startswith(prefix) and substring.endswith(suffix) and middle in substring[len(prefix):len(substring) - len(suffix)]:
                    min_length = min(min_length, len(substring))

        return min_length if min_length != float('inf') else -1
