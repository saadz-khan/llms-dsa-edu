class Solution(object):
    def maxSum(self, nums, k, m):
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        
        # Precompute min_prefix array
        min_prefix = [float('inf')] * (n + 1)
        min_prefix[0] = prefix[0]
        for i in range(1, n + 1):
            min_prefix[i] = min(min_prefix[i - 1], prefix[i])
        
        # Initialize DP for k=1
        prev_dp = [-float('inf')] * n
        current_max = -float('inf')
        for i in range(n):
            if i >= m - 1:
                a_max = i - m + 1
                min_val = min_prefix[a_max]
                current_sum = prefix[i + 1] - min_val
                current_max = max(current_max, current_sum)
            prev_dp[i] = current_max
        
        if k == 1:
            return current_max if current_max != -float('inf') else -sum(x for x in nums if x < 0)
        
        # Process for k >= 2
        for j in range(2, k + 1):
            curr_dp = [-float('inf')] * n
            a_min = (j - 1) * m  # Minimum starting index for current subarray
            from collections import deque
            dq = deque()
            
            for i in range(n):
                a_max_i = i - m + 1  # Maximum starting index for current subarray ending at i
                
                # Check if current i can contribute to a valid subarray
                if a_min <= a_max_i and a_max_i >= 0:
                    # Add possible new a values to deque
                    start_a = a_min
                    end_a = a_max_i
                    # We need to add a from max(start_a, previous a_max_i +1) to current a_max_i
                    # For the first i, previous a_max_i is -1, so start at a_min
                    for a in range(start_a, end_a + 1):
                        if a < 0:
                            continue
                        # Compute term = prev_dp[a-1] - prefix[a] if a > 0 else -prefix[a]
                        if a > 0:
                            if prev_dp[a - 1] == -float('inf'):
                                term = -float('inf')
                            else:
                                term = prev_dp[a - 1] - prefix[a]
                        else:
                            term = -prefix[a]
                        # Maintain deque in descending order
                        while dq and dq[-1][0] <= term:
                            dq.pop()
                        dq.append((term, a))
                    
                    # Remove elements from front that are out of the a_min range
                    while dq and dq[0][1] < a_min:
                        dq.popleft()
                    
                    if dq:
                        current_candidate = dq[0][0]
                    else:
                        current_candidate = -float('inf')
                    
                    candidate = prefix[i + 1] + current_candidate
                else:
                    candidate = -float('inf')
                
                # Update current_dp[i]
                if i > 0:
                    curr_dp[i] = max(curr_dp[i - 1], candidate)
                else:
                    curr_dp[i] = candidate
            
            prev_dp = curr_dp
        
        result = max(prev_dp)
        return result if result != -float('inf') else -sum(x for x in nums if x < 0)