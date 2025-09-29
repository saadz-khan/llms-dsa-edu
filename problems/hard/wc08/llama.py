class Solution(object):
    def beautifulNumbers(self, l, r):
        """
        :type l: int
        :type r: int
        :rtype: int
        """
        def is_beautiful(n):
            product = 1
            sum_digits = 0
            for digit in str(n):
                product *= int(digit)
                sum_digits += int(digit)
            return product % sum_digits == 0


        def prefix_sum(max_num):
            prefix = [0] * (max_num + 1)
            for num in range(1, max_num + 1):
                prefix[num] = prefix[num - 1] + (1 if is_beautiful(num) else 0)
            return prefix


        prefix = prefix_sum(r)
        return prefix[r] - prefix[l - 1]