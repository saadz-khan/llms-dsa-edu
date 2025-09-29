class Solution(object):
    def beautifulNumbers(self, l, r):
        """
        :type l: int
        :type r: int
        :rtype: int
        """
        def count_no_zero(x):
            if x < 1:
                return 0
            s = str(x)
            n = len(s)
            from functools import lru_cache


            @lru_cache(maxsize=None)
            def dp(pos, tight, leading_zero):
                if pos == n:
                    return 0 if leading_zero else 1
                limit = int(s[pos]) if tight else 9
                total = 0
                for d in range(0, limit + 1):
                    new_tight = tight and (d == limit)
                    new_leading_zero = leading_zero and (d == 0)
                    if new_leading_zero:
                        res = dp(pos + 1, new_tight, new_leading_zero)
                        total += res
                    else:
                        if d == 0:
                            continue
                        else:
                            res = dp(pos + 1, new_tight, False)
                            total += res
                return total
            return dp(0, True, True)


        case1 = (r - l + 1) - (count_no_zero(r) - count_no_zero(l - 1))


        case2 = 0
        for num in range(l, r + 1):
            s = 0
            p = 1
            has_zero = False
            n = num
            while n > 0:
                d = n % 10
                if d == 0:
                    has_zero = True
                    break
                s += d
                p *= d
                n = n // 10
            if not has_zero:
                if s != 0 and p % s == 0:
                    case2 += 1


        return case1 + case2