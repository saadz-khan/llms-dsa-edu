class Solution:
    def countNonDecreasingSubarrays(self, nums: list[int], k: int) -> int:
        n = len(nums)
        result = 0
        left = 0
        operations = 0

        # Iterate with the right pointer over the array
        for right in range(n):
            # Calculate the number of operations needed to make nums[right] >= nums[right-1]
            if right > 0 and nums[right] < nums[right - 1]:
                operations += (nums[right - 1] - nums[right])

            # Shrink the window from the left if the number of operations exceeds k
            while operations > k:
                if nums[left] > nums[left + 1]:
                    operations -= (nums[left] - nums[left + 1])
                left += 1

            # The valid subarrays are those that end at 'right' and start from 'left' to 'right'
            result += (right - left + 1)

        return result
