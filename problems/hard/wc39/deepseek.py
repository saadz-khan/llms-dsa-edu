class Solution(object):
    def countSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        count = 0
        n = len(s)
        # Initialize DP tables: current and previous
        prev_dp = {}
        for i in range(n):
            x = int(s[i])
            if x == 0:
                prev_dp = {}
                continue
            # Initialize current_dp for the current digit
            current_dp = {}
            # Single-digit case
            current_dp[(x, 0)] = 1
            count += 1
            # Update current_dp based on prev_dp
            for (i_prev, j_prev), cnt in prev_dp.items():
                new_j = (j_prev * 10 + x) % i_prev
                if (i_prev, new_j) in current_dp:
                    current_dp[(i_prev, new_j)] += cnt
                else:
                    current_dp[(i_prev, new_j)] = cnt
                if new_j == 0:
                    count += cnt
            # Update prev_dp for the next iteration
            prev_dp = current_dp
        return count
