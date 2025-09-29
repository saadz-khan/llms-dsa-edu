from collections import defaultdict


class Solution(object):
    def largestInteger(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        freq = defaultdict(int)
        n = len(nums)
        # Iterate through each possible start index of subarrays of size k
        for i in range(n - k + 1):
            subarray = nums[i:i+k]
            unique_elements = set(subarray)
            for num in unique_elements:
                freq[num] += 1
        # Find the maximum number with exactly one occurrence
        max_num = -1
        for num in freq:
            if freq[num] == 1 and num > max_num:
                max_num = num
        return max_num
