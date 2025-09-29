class Solution(object):
    def countNumbers(self, l, r, b):
        """
        :type l: str
        :type r: str
        :type b: int
        :rtype: int
        """
        MOD = 10**9 + 7
        
        # Count numbers with non-decreasing digits <= r
        count_r = self.count_non_decreasing(int(r), b)
        
        # Count numbers with non-decreasing digits <= l-1
        l_int = int(l)
        if l_int == 0:
            count_l_minus_1 = 0
        else:
            count_l_minus_1 = self.count_non_decreasing(l_int - 1, b)
        
        return (count_r - count_l_minus_1) % MOD
    
    def count_non_decreasing(self, upper_limit, b):
        MOD = 10**9 + 7
        
        # Convert upper_limit to base b representation
        upper_limit_base_b = self.convert_to_base(upper_limit, b)
        
        # Initialize memoization table
        memo = {}
        
        # Define recursive function for digit DP
        def dp(pos, tight, prev_digit):
            if pos == len(upper_limit_base_b):
                return 1
            
            state = (pos, tight, prev_digit)
            if state in memo:
                return memo[state]
            
            limit = int(upper_limit_base_b[pos]) if tight else (b - 1)
            count = 0
            
            for d in range(limit + 1):
                if prev_digit != -1 and d < prev_digit:
                    continue
                
                new_tight = tight and (d == limit)
                count = (count + dp(pos + 1, new_tight, d)) % MOD
            
            memo[state] = count
            return count
        
        return dp(0, True, -1)
    
    def convert_to_base(self, num, b):
        if num == 0:
            return "0"
        
        result = ""
        while num > 0:
            digit = num % b
            result = str(digit) + result
            num //= b
        
        return result