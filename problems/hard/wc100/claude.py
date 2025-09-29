import heapq

class Solution(object):
    def minimumPairRemoval(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 1:
            return 0
        
        # Check if already non-decreasing
        is_sorted = True
        for i in range(n-1):
            if nums[i] > nums[i+1]:
                is_sorted = False
                break
        if is_sorted:
            return 0
        
        # Initialize virtual linked list
        next_idx = {i: i + 1 if i < n - 1 else -1 for i in range(n)}
        prev_idx = {i: i - 1 if i > 0 else -1 for i in range(n)}
        
        # Initialize priority queue with valid pairs
        pq = []
        for i in range(n-1):
            heapq.heappush(pq, (nums[i] + nums[i+1], i))
        
        # Track removed indices
        removed = set()
        
        operations = 0
        values = nums[:]  # Fixed: using slice notation to make a copy in Python 2
        
        while pq and len(removed) < n - 1:  # Continue until almost all elements are removed
            min_sum, idx = heapq.heappop(pq)
            
            # Skip invalid pairs
            if idx in removed:
                continue
                
            next_i = next_idx[idx]
            if next_i == -1 or next_i in removed:
                continue
            
            # Verify sum is still valid
            if values[idx] + values[next_i] != min_sum:
                heapq.heappush(pq, (values[idx] + values[next_i], idx))
                continue
            
            # Merge the pair
            values[idx] = min_sum
            removed.add(next_i)
            
            # Update virtual linked list
            next_idx[idx] = next_idx[next_i]
            if next_idx[next_i] != -1:
                prev_idx[next_idx[next_i]] = idx
            
            # Add new potential pairs
            prev_i = prev_idx[idx]
            if prev_i != -1 and prev_i not in removed:
                heapq.heappush(pq, (values[prev_i] + values[idx], prev_i))
            
            if next_idx[idx] != -1 and next_idx[idx] not in removed:
                heapq.heappush(pq, (values[idx] + values[next_idx[idx]], idx))
            
            operations += 1
            
            # Check if we've achieved non-decreasing order
            if operations == n - 1 or self.is_non_decreasing(values, next_idx, removed):
                break
        
        return operations
    
    def is_non_decreasing(self, values, next_idx, removed):
        """Check if the remaining elements are in non-decreasing order."""
        curr = 0
        while curr != -1 and next_idx[curr] != -1:
            next_curr = next_idx[curr]
            if next_curr not in removed and values[curr] > values[next_curr]:
                return False
            curr = next_curr
        return True