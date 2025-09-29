class Solution(object):
    def smallestIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in range(len(nums)):
            num = nums[i]
            digit_sum = 0
            # Handle 0 explicitly since the while loop won't run
            if num == 0:
                digit_sum = 0
            else:
                temp = num
                while temp:
                    digit_sum += temp % 10
                    temp //= 10
            # Check if digit sum matches the index
            if digit_sum == i:
                return i
        return -1
