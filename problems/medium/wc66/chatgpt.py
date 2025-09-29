from itertools import combinations

class Solution(object):
    def checkEqualPartitions(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: bool
        """
        def prod(lst):
            result = 1
            for num in lst:
                result *= num
            return result

        n = len(nums)
        total_subsets = 1 << n  # 2^n subsets

        for mask in range(1, total_subsets - 1):
            subset1 = []
            subset2 = []

            for i in range(n):
                if mask & (1 << i):
                    subset1.append(nums[i])
                else:
                    subset2.append(nums[i])

            if prod(subset1) == target and prod(subset2) == target:
                return True

        return False
