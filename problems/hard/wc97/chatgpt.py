class Solution(object):
    def countNumbers(self, l, r, b):
        MOD = 10**9 + 7

        def str_to_int(s):
            res = 0
            for ch in s:
                res = res * 10 + ord(ch) - ord('0')
            return res

        L = str_to_int(l)
        R = str_to_int(r)

        # Digit DP: count how many base-b numbers with non-decreasing digits
        # are <= limit (a base-10 integer)

        def count(limit):
            digits = []

            # Convert limit to base-b digit list
            num = limit
            if num == 0:
                digits = [0]
            else:
                while num > 0:
                    digits.append(num % b)
                    num //= b
                digits.reverse()

            n = len(digits)
            memo = {}

            def dp(pos, prev_digit, tight, leading_zero):
                key = (pos, prev_digit, tight, leading_zero)
                if key in memo:
                    return memo[key]

                if pos == n:
                    return 0 if leading_zero else 1

                limit_digit = digits[pos] if tight else b - 1
                total = 0
                for d in range(0, limit_digit + 1):
                    if not leading_zero and d < prev_digit:
                        continue  # must be non-decreasing
                    new_tight = tight and (d == limit_digit)
                    new_leading_zero = leading_zero and d == 0
                    total += dp(pos + 1, d if not new_leading_zero else 0, new_tight, new_leading_zero)
                    total %= MOD

                memo[key] = total
                return total

            return dp(0, 0, True, True)

        total = (count(R) - count(L - 1)) % MOD
        return total
