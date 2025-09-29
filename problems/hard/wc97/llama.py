class Solution(object):
    def countNumbers(self, l, r, b):
        MOD = 10**9 + 7

        def convert_to_base_b(num_str, b):
            num = 0
            for digit in num_str:
                num = num * 10 + int(digit)
            if num == 0:
                return [0]
            digits = []
            while num > 0:
                digits.append(num % b)
                num //= b
            return digits[::-1]

        def dp(num_str, b):
            digits = convert_to_base_b(num_str, b)
            n = len(digits)
            memo = {}

            def dfs(pos, prev, limit):
                if pos == n:
                    return 1
                if (pos, prev, limit) in memo:
                    return memo[(pos, prev, limit)]
                up = digits[pos] if limit else b - 1
                count = 0
                for digit in range(up + 1):
                    if digit >= prev:
                        count += dfs(pos + 1, digit, limit and digit == up)
                        count %= MOD
                memo[(pos, prev, limit)] = count
                return count

            return dfs(0, -1, True)

        return (dp(r, b) - dp(str(int(l) - 1), b)) % MOD

# Example usage:
#solution = Solution()
#print(solution.countNumbers("23", "28", 8))  # Output: 3
#print(solution.countNumbers("2", "7", 2))  # Output: 2
