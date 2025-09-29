class Solution(object):
    def minimumPairRemoval(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        import heapq

        class Pair:
            def __init__(self, i, total):
                self.i = i
                self.total = total

            def __lt__(self, other):
                return self.total < other.total or (self.total == other.total and self.i < other.i)

        from collections import deque

        n = len(nums)
        if n <= 1:
            return 0

        # Track indices of active elements
        nums = deque(nums)
        operations = 0

        while True:
            # Check if the array is non-decreasing
            is_sorted = True
            for i in range(len(nums) - 1):
                if nums[i] > nums[i + 1]:
                    is_sorted = False
                    break
            if is_sorted:
                break

            # Find the leftmost minimum sum pair
            min_sum = float('inf')
            min_idx = -1
            for i in range(len(nums) - 1):
                pair_sum = nums[i] + nums[i + 1]
                if pair_sum < min_sum:
                    min_sum = pair_sum
                    min_idx = i

            # Replace the pair with their sum
            summed_value = nums[min_idx] + nums[min_idx + 1]
            nums[min_idx] = summed_value
            del nums[min_idx + 1]
            operations += 1

        return operations
