from typing import List

class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        count = 0
        
        for start in range(n):
            operations = 0
            last_value = nums[start]
            
            # Every single element subarray is non-decreasing
            count += 1
            
            for end in range(start + 1, n):
                current = nums[end]
                
                if current < last_value:
                    # Operations needed to make current >= last_value
                    ops_needed = last_value - current
                    operations += ops_needed
                    
                    # If too many operations, can't extend further
                    if operations > k:
                        break
                    
                    # After operations, current becomes equal to last_value (not greater)
                    # So last_value remains unchanged
                else:
                    # No operations needed, update last_value
                    last_value = current
                
                # This subarray can be made non-decreasing
                count += 1
        
        return count