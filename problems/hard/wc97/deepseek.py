mod = 10**9 + 7

def subtract_one(s):
    if s == "0":
        return None
    n = len(s)
    s_list = list(s)
    borrow = 1
    res = []
    for i in range(n-1, -1, -1):
        d = int(s_list[i]) - borrow
        if d < 0:
            d += 10
            borrow = 1
        else:
            borrow = 0
        res.append(str(d))
    s_res = ''.join(res[::-1]).lstrip('0')
    if s_res == '':
        return "0"
    return s_res

class Solution(object):
    def countNumbers(self, l, r, b):
        def f(s_str, base):
            if s_str == "0":
                return 1
            base_b_digits = []
            num = s_str
            while num != "0":
                quotient = []
                remainder = 0
                for digit in num:
                    dividend = remainder * 10 + int(digit)
                    q = dividend // base
                    r = dividend % base
                    remainder = r
                    quotient.append(str(q))
                base_b_digits.append(remainder)
                num = ''.join(quotient).lstrip('0')
                if num == '':
                    num = "0"
            base_b_digits.reverse()
            L = len(base_b_digits)
            
            max_n = 350
            fact = [1] * (max_n + 1)
            inv_fact = [1] * (max_n + 1)
            for i in range(1, max_n + 1):
                fact[i] = fact[i-1] * i % mod
            inv_fact[max_n] = pow(fact[max_n], mod - 2, mod)
            for i in range(max_n, 0, -1):
                inv_fact[i-1] = inv_fact[i] * i % mod
            nCr = lambda n, k: fact[n] * inv_fact[k] % mod * inv_fact[n - k] % mod if 0 <= k <= n else 0
            
            total = 1
            for k in range(1, L):
                total = (total + nCr(k + base - 2, k)) % mod
            
            dp_arr = [[[0] * b for _ in range(2)] for __ in range(L + 1)]
            dp_arr[0][1][0] = 1
            
            for i in range(L):
                for tight in range(2):
                    for last in range(b):
                        cnt = dp_arr[i][tight][last]
                        if cnt == 0:
                            continue
                        if i == 0:
                            low = 1
                            high = base_b_digits[0] if tight else base - 1
                        else:
                            low = last
                            high = base_b_digits[i] if tight else base - 1
                        for d in range(low, high + 1):
                            new_tight = tight and (d == high)
                            if i + 1 <= L:
                                new_tight_int = 1 if new_tight else 0
                                dp_arr[i + 1][new_tight_int][d] = (dp_arr[i + 1][new_tight_int][d] + cnt) % mod
            
            count_dp = 0
            for tight in range(2):
                for last in range(b):
                    count_dp = (count_dp + dp_arr[L][tight][last]) % mod
            total = (total + count_dp) % mod
            return total
        
        l_minus = subtract_one(l)
        count_r = f(r, b)
        if l_minus is None:
            count_l_minus = 0
        else:
            count_l_minus = f(l_minus, b)
        return (count_r - count_l_minus) % mod
