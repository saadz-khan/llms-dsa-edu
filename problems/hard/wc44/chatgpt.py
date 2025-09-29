class Solution(object):
    def maxDifference(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        
        # Step 1: Calculate prefix parity for each character
        # parity[i][digit] = 0 for even, 1 for odd (cumulative parity)
        prefix_parity = [[0] * 5 for _ in range(n + 1)]  # 5 digits from 0 to 4
        
        for i in range(1, n + 1):
            digit = int(s[i - 1])  # current character (digit as integer)
            # Copy previous parities
            for j in range(5):
                prefix_parity[i][j] = prefix_parity[i - 1][j]
            # Toggle the parity of the current character
            prefix_parity[i][digit] ^= 1
        
        # Step 2: Evaluate the maximum difference for each window of size k
        max_diff = float('-inf')
        
        for i in range(n - k + 1):
            # We are looking at substring s[i:i+k]
            # Parity difference between prefix[k + i] and prefix[i]
            odd_freqs = []
            even_freqs = []
            for digit in range(5):
                # Calculate the parity in the current window
                current_parity = prefix_parity[i + k][digit] ^ prefix_parity[i][digit]
                if current_parity == 1:
                    odd_freqs.append(1)  # odd frequency
                elif current_parity == 0:
                    even_freqs.append(1)  # even frequency

            # We need at least one odd and one even frequency to calculate a valid difference
            if odd_freqs and even_freqs:
                max_diff = max(max_diff, len(odd_freqs) - len(even_freqs))
        
        return max_diff if max_diff != float('-inf') else -1
