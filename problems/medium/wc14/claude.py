class Solution:
    def findMaxSum(self, nums1, nums2, k):
        """
        For each index i, find indices j where nums1[j] < nums1[i],
        then select at most k largest values from nums2[j] to maximize the sum.
        
        :type nums1: List[int]
        :type nums2: List[int]
        :type k: int
        :rtype: List[int]
        """
        n = len(nums1)
        
        # Create a list of indices sorted by nums1 values
        # This allows us to efficiently find all indices with smaller values
        sorted_indices = sorted(range(n), key=lambda i: nums1[i])
        
        # Pre-process: for each distinct value in nums1, compute its result
        # Then apply it to all indices with that value
        
        # Dictionary mapping from value to a set of indices with that value
        value_indices = {}
        for i in range(n):
            val = nums1[i]
            if val not in value_indices:
                value_indices[val] = []
            value_indices[val].append(i)
        
        # Dictionary to store results for each distinct value
        value_results = {}
        
        # Process values in ascending order
        values = sorted(value_indices.keys())
        for val in values:
            # Find all indices with smaller values
            smaller_indices = []
            for idx in sorted_indices:
                if nums1[idx] >= val:
                    break
                smaller_indices.append(idx)
            
            # Collect nums2 values for these indices
            smaller_values = [nums2[i] for i in smaller_indices]
            
            # Sort in descending order to find top k
            smaller_values.sort(reverse=True)
            
            # Compute sum of top k (or all if fewer than k)
            value_results[val] = sum(smaller_values[:min(k, len(smaller_values))])
        
        # Fill in the result array
        result = [0] * n
        for val, indices in value_indices.items():
            for idx in indices:
                result[idx] = value_results[val]
        
        return result