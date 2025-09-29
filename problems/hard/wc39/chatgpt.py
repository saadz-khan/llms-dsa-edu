import copy

class Solution(object):
    def countSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        count = 0
        
        # We will keep track of the current and previous dp arrays
        # prev_dp[i] is a dictionary mapping remainder j to count for divisor i
        prev_dp = [{} for _ in range(10)]  # To store dp for the previous index
        current_dp = [{} for _ in range(10)]  # To store dp for the current index
        
        # Iterate through each index of the string
        for index in range(n):
            x = int(s[index])  # The current digit
            if x == 0:  # Skip zero digits as they can't be used for divisibility
                continue
            
            # Reset the current_dp for each possible i
            for i in range(1, 10):
                current_dp[i] = copy.deepcopy(prev_dp[i])  # Deep copy the previous state
            
            # Add the current digit as a new substring ending at this index
            current_dp[x][x] = current_dp[x].get(x, 0) + 1
            count += current_dp[x][x]  # Count single digit substrings that are divisible by themselves

            # Update dp for all possible divisors and remainders
            for i in range(1, 10):
                for remainder, num in prev_dp[i].items():
                    new_remainder = (remainder * 10 + x) % i
                    current_dp[i][new_remainder] = current_dp[i].get(new_remainder, 0) + num
                    count += current_dp[i][new_remainder]
            
            # Update prev_dp for the next iteration
            prev_dp = [copy.deepcopy(current_dp[i]) for i in range(10)]

        return count
