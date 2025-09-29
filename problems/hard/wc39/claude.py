class Solution(object):
    def countSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        result = 0
        
        # For each index, we only need to track remainders for values up to 9
        # (since the last digit can only be 0-9)
        # dp[i][j] = number of substrings ending at current position with remainder j when divided by i
        prev_dp = [[0] * 10 for _ in range(10)]
        curr_dp = [[0] * 10 for _ in range(10)]
        
        for i in range(n):
            digit = int(s[i])
            
            # Reset current DP state
            curr_dp = [[0] * 10 for _ in range(10)]
            
            # Case 1: Single digit substring
            if digit != 0:  # Can't divide by 0
                # A single digit is always divisible by itself
                curr_dp[digit][0] += 1
                result += 1
            
            # Case 2: Extend previous substrings with current digit
            for last in range(1, 10):  # Last digits 1-9 (can't divide by 0)
                for remainder in range(last):
                    # Transition formula:
                    # For each previous substring with remainder 'remainder' when divided by 'last',
                    # append current digit and compute new remainder
                    new_remainder = (remainder * 10 + digit) % last
                    curr_dp[last][new_remainder] += prev_dp[last][remainder]
                    
                    # If the new remainder is 0, it means the new substring is divisible by the last digit
                    if new_remainder == 0:
                        result += prev_dp[last][remainder]
            
            # Update dp for the next iteration
            prev_dp = curr_dp
        
        return result