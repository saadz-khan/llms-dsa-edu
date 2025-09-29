class Solution(object):
    def checkEqualPartitions(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: bool
        """
        # Calculate product of all elements
        total_product = 1
        for num in nums:
            total_product *= num
        
        # If total_product is not a perfect square of target, return False
        if total_product != target * target:
            return False
        
        # Use backtracking to find a subset with product equal to target
        n = len(nums)
        
        def backtrack(index, current_product):
            # Base case: if we've processed all elements
            if index == n:
                # We've found a valid partition if product equals target
                return current_product == target
            
            # Try including the current element in subset 1
            if backtrack(index + 1, current_product * nums[index]):
                return True
            
            # Try excluding the current element (it goes to subset 2)
            if backtrack(index + 1, current_product):
                return True
            
            return False
        
        # Start backtracking from index 0 with product 1
        # If any empty subset is not allowed, we need to ensure at least one element is picked
        for i in range(n):
            # Try picking the first element for subset 1
            subset1 = [nums[i]]
            subset2 = nums[:i] + nums[i+1:]
            
            # Check if we can partition the remaining elements
            product1 = nums[i]
            remaining_target = target / product1
            
            # If remaining_target is not an integer, skip this starting element
            if target % product1 != 0:
                continue
                
            # Start a new backtracking from the remaining elements
            remaining_nums = nums[:i] + nums[i+1:]
            
            def can_form_product(elements, start, current_product, target_product):
                if current_product == target_product:
                    return True
                
                if current_product > target_product or start == len(elements):
                    return False
                
                # Include current element
                if can_form_product(elements, start + 1, current_product * elements[start], target_product):
                    return True
                
                # Exclude current element
                if can_form_product(elements, start + 1, current_product, target_product):
                    return True
                
                return False
            
            if can_form_product(remaining_nums, 0, 1, remaining_target):
                return True
        
        return False