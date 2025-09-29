class Solution(object):
    def beautifulNumbers(self, l, r):
        """
        :type l: int
        :type r: int
        :rtype: int
        """
        from functools import lru_cache

        def count_beautiful_up_to(x):
            digits = list(map(int, str(x)))
            n = len(digits)

            @lru_cache(None)
            def dp(pos, tight, digit_sum, digit_product, leading_zero):
                if pos == n:
                    if leading_zero:
                        return 0  # ignore leading zeros-only numbers
                    if digit_sum == 0:
                        return 0  # avoid division by zero
                    return 1 if digit_product % digit_sum == 0 else 0

                limit = digits[pos] if tight else 9
                total = 0

                for d in range(0, limit + 1):
                    new_tight = tight and (d == limit)
                    new_leading_zero = leading_zero and d == 0
                    new_sum = digit_sum if new_leading_zero else digit_sum + d
                    new_prod = digit_product if new_leading_zero else (digit_product * d if d != 0 else 0)
                    if new_leading_zero:
                        # treat leading zeros as 1 product
                        total += dp(pos + 1, new_tight, new_sum, new_prod, True)
                    else:
                        total += dp(pos + 1, new_tight, new_sum, new_prod, False)

                return total

            return dp(0, True, 0, 1, True)

        return count_beautiful_up_to(r) - count_beautiful_up_to(l - 1)
