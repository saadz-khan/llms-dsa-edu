class Solution(object):
    def maximumCount(self, nums, queries):
        MAX_N = 10**5 + 1
        is_prime = [True] * MAX_N
        is_prime[0] = is_prime[1] = False
        for i in range(2, int(MAX_N ** 0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, MAX_N, i):
                    is_prime[j] = False

        results = []
        for idx, val in queries:
            nums[idx] = val

            max_count = 0
            for k in range(1, len(nums)):
                left_distinct_primes = len(set([num for num in nums[:k] if is_prime[num]]))
                right_distinct_primes = len(set([num for num in nums[k:] if is_prime[num]]))
                max_count = max(max_count, left_distinct_primes + right_distinct_primes)

            results.append(max_count)

        return results
