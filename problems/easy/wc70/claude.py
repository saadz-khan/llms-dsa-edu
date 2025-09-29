class Solution(object):
    def minCuttingCost(self, n, m, k):
        """
        :type n: int
        :type m: int
        :type k: int
        :rtype: int
        """
        # If both logs can fit directly, no cutting needed
        if n <= k and m <= k:
            return 0
        
        # If both logs are too big, we need to cut both
        if n > k and m > k:
            # First approach: put pieces of both logs in each truck
            # Since we need exactly 3 trucks, we need to make 3 pieces
            # We'll try all valid combinations and take the minimum cost
            
            min_cost = float('inf')
            
            # Let's define what goes in each truck
            # truck1, truck2, truck3
            
            # Try all valid ways to cut the first log
            for i in range(1, min(n, k) + 1):
                remaining = n - i
                
                # If the remaining piece is too big, we need to cut it again
                if remaining > k:
                    # The remaining piece must be split into two pieces
                    for j in range(1, min(remaining, k) + 1):
                        piece3 = remaining - j
                        
                        # All pieces must be ≤ k
                        if piece3 <= k:
                            # Cost of first cut: i * remaining
                            # Cost of second cut: j * piece3
                            cost = i * remaining + j * piece3
                            
                            # Try to place m without cutting
                            if m <= k:
                                min_cost = min(min_cost, cost)
                            else:
                                # We need to cut m as well
                                # Since we already have 3 pieces, we need to combine some
                                # We can combine with any of the cut pieces from n
                                # We need to try all options
                                
                                # Determine how much space is left in each truck
                                space_left = [k - i, k - j, k - piece3]
                                
                                # Sort to get the largest space first
                                space_left.sort(reverse=True)
                                
                                # If the largest space can fit m, we're done
                                if space_left[0] >= m:
                                    min_cost = min(min_cost, cost)
                                else:
                                    # Try cutting m to fit in the available spaces
                                    for p in range(1, min(m, space_left[0]) + 1):
                                        remaining_m = m - p
                                        
                                        # If remaining piece fits in the second truck
                                        if remaining_m <= space_left[1]:
                                            cut_cost = p * remaining_m
                                            min_cost = min(min_cost, cost + cut_cost)
            
            # Alternative approach: keep one log intact and cut the other
            if n <= k:
                # Keep n intact, cut m
                cut_cost = self.min_cost_for_one_log(m, k)
                min_cost = min(min_cost, cut_cost)
            elif m <= k:
                # Keep m intact, cut n
                cut_cost = self.min_cost_for_one_log(n, k)
                min_cost = min(min_cost, cut_cost)
            
            return min_cost
        
        # Only one log needs cutting
        if n > k:
            return self.min_cost_for_one_log(n, k)
        else:  # m > k
            return self.min_cost_for_one_log(m, k)
    
    def min_cost_for_one_log(self, length, k):
        """Helper function to find minimum cost to cut one log"""
        # We need to cut the log into exactly 2 pieces
        # since we have 3 trucks total and one truck will have the other log
        
        min_cost = float('inf')
        for i in range(1, min(length, k) + 1):
            remaining = length - i
            if remaining <= k:  # Both pieces must fit in trucks
                cost = i * remaining
                min_cost = min(min_cost, cost)
        
        return min_cost