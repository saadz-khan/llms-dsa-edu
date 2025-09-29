from collections import defaultdict


class Solution(object):
    def largestInteger(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        count_map = defaultdict(int)
        for i in range(len(nums) - k + 1):
            subarray = nums[i:i+k]
            unique_nums = set(subarray)
            for num in unique_nums:
                count_map[num] += 1
        
        almost_missing = [num for num, count in count_map.items() if count == 1]
        return max(almost_missing) if almost_missing else -1
