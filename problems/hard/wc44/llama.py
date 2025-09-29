class Solution(object):
    def maxDifference(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        max_diff = -1
        for a in range(10):
            for b in range(a + 1, 10):
                status = 0
                diff = 0
                freq_a = 0
                freq_b = 0
                for i in range(k):
                    if s[i] == str(a):
                        status ^= 1
                        freq_a += 1
                    elif s[i] == str(b):
                        status ^= 2
                        freq_b += 1
                if freq_a % 2 == 1 and freq_b % 2 == 0:
                    diff = freq_a - freq_b
                elif freq_a % 2 == 0 and freq_b % 2 == 1:
                    diff = freq_b - freq_a
                max_diff = max(max_diff, diff)
                for i in range(k, n):
                    if s[i - k] == str(a):
                        status ^= 1
                        freq_a -= 1
                    elif s[i - k] == str(b):
                        status ^= 2
                        freq_b -= 1
                    if s[i] == str(a):
                        status ^= 1
                        freq_a += 1
                    elif s[i] == str(b):
                        status ^= 2
                        freq_b += 1
                    if freq_a % 2 == 1 and freq_b % 2 == 0:
                        diff = freq_a - freq_b
                    elif freq_a % 2 == 0 and freq_b % 2 == 1:
                        diff = freq_b - freq_a
                    max_diff = max(max_diff, diff)
        return max_diff
