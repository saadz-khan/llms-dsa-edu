from collections import Counter

class Solution:
    def findValidPair(self, s: str) -> str:
        # Step 1: Count occurrences of each digit
        freq = Counter(s)

        # Step 2: Traverse the string to find the first valid pair
        for i in range(len(s) - 1):
            if s[i] != s[i + 1] and freq[s[i]] == int(s[i]) and freq[s[i + 1]] == int(s[i + 1]):
                return s[i] + s[i + 1]

        return ""
