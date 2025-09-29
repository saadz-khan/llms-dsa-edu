class Solution(object):
    def permute(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[int]
        """
        # For small values of n, we can generate all permutations directly
        permutations = []
        self.generate_alternating_permutations(n, [], range(1, n+1), permutations)
        
        # Sort lexicographically
        permutations.sort()
        
        # Return kth permutation or empty list if k is out of range
        return permutations[k-1] if k <= len(permutations) else []
    
    def generate_alternating_permutations(self, n, current, remaining, result):
        """Generate all alternating permutations using backtracking."""
        if len(current) == n:
            result.append(current[:])
            return
        
        for i, num in enumerate(remaining):
            # Check if adding this number maintains the alternating property
            if not current or (current[-1] % 2 != num % 2):
                current.append(num)
                new_remaining = remaining[:i] + remaining[i+1:]
                self.generate_alternating_permutations(n, current, new_remaining, result)
                current.pop()