class Solution(object):
    def resultArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        from collections import defaultdict

        result = [0] * k
        mod_count = defaultdict(int)  # map of {mod_val: count}

        for num in nums:
            new_mod_count = defaultdict(int)
            
            # extend all previous subarrays with current num
            for mod_val, count in mod_count.items():
                new_val = (mod_val * num) % k
                new_mod_count[new_val] += count
            
            # start new subarray with only current num
            new_mod_count[num % k] += 1

            # add to result
            for mod_val, count in new_mod_count.items():
                result[mod_val] += count

            mod_count = new_mod_count  # move to next

        return result
