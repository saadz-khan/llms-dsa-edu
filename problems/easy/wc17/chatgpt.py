from collections import Counter

class Solution(object):
    def largestInteger(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        # Case 1: k = 1
        if k == 1:
            # If k = 1, find the largest element that occurs exactly once
            count = Counter(nums)
            # Return the largest element that appears exactly once
            for num in sorted(count.keys(), reverse=True):
                if count[num] == 1:
                    return num
            return -1
        
        # Case 2: k = n (subarray size is the entire array)
        if k == n:
            # If k = n, the only possible subarray is the entire array, so return the largest element
            return max(nums)

        # Case 3: 1 < k < n (subarrays of size k within the array)
        count_map = Counter()
        for i in range(n - k + 1):
            for j in range(k):
                count_map[nums[i + j]] += 1

        # Find the largest element that appears in exactly one subarray
        max_num = -1
        for num in count_map:
            if count_map[num] == 1:
                max_num = max(max_num, num)
        
        return max_num
