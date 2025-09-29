class Solution(object):
    def sumOfGoodNumbers(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        sum_good = 0
        n = len(nums)
        for i in range(n):
            left_ok = True
            right_ok = True
            # Check left neighbor at distance k
            left = i - k
            if left >= 0:
                if nums[i] <= nums[left]:
                    left_ok = False
            # Check right neighbor at distance k
            right = i + k
            if right < n:
                if nums[i] <= nums[right]:
                    right_ok = False
            # If both conditions satisfied, add to sum
            if left_ok and right_ok:
                sum_good += nums[i]
        return sum_good
