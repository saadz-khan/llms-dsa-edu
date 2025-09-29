class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        count = 0

        for i in range(n):
            max_operations = k
            prev = nums[i]
            count += 1  # Single-element subarray is always non-decreasing

            for j in range(i + 1, n):
                if nums[j] < prev:
                    required = prev - nums[j]
                    if required > max_operations:
                        break
                    max_operations -= required
                    prev = nums[j] + required
                else:
                    prev = nums[j]
                count += 1

        return count
