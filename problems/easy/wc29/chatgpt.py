class Solution(object):
    def hasSpecialSubstring(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        n = len(s)
        if k > n:
            return False

        count = 1  # Count consecutive occurrences of the same character

        for i in range(1, n):
            if s[i] == s[i - 1]:  # Continue the sequence
                count += 1
            else:
                count = 1  # Reset when encountering a different character

            # We found a substring of length exactly k
            if count == k:
                before = s[i - k] if i - k >= 0 else None
                after = s[i + 1] if i + 1 < n else None

                # The substring must be isolated
                if (before is None or before != s[i]) and (after is None or after != s[i]):
                    return True

        return False
