class Solution(object):
    def maxDifference(self, s, k):
        max_diff = -float('inf')
        chars = ['0', '1', '2', '3', '4']
        n = len(s)
        for a in chars:
            for b in chars:
                if a == b:
                    continue
                # Precompute prefix sums for a and b
                pre_a = [0] * (n + 1)
                pre_b = [0] * (n + 1)
                for i in range(n):
                    pre_a[i+1] = pre_a[i] + (s[i] == a)
                    pre_b[i+1] = pre_b[i] + (s[i] == b)
                # Dictionary to track minimum delta_i for each parity pair (pa_i, pb_i)
                parity_dict = {}
                # The initial state (i=0) is added first
                delta_0 = pre_a[0] - pre_b[0]
                initial_pa = pre_a[0] % 2
                initial_pb = pre_b[0] % 2
                parity_dict[(initial_pa, initial_pb)] = delta_0
                for j in range(n):
                    current_j = j + 1
                    if current_j < k:
                        continue
                    # Update parity_dict with i = current_j -k
                    i = current_j - k
                    if i >= 0:
                        pa_i = pre_a[i] % 2
                        pb_i = pre_b[i] % 2
                        delta_i = pre_a[i] - pre_b[i]
                        if (pa_i, pb_i) in parity_dict:
                            if delta_i < parity_dict[(pa_i, pb_i)]:
                                parity_dict[(pa_i, pb_i)] = delta_i
                        else:
                            parity_dict[(pa_i, pb_i)] = delta_i
                    # Compute required parity for current_j
                    pa_j = pre_a[current_j] % 2
                    pb_j = pre_b[current_j] % 2
                    required_pa = (1 - pa_j) % 2  # Ensures a's frequency is odd
                    required_pb = pb_j             # Ensures b's frequency is even
                    if (required_pa, required_pb) in parity_dict:
                        best_delta_i = parity_dict[(required_pa, required_pb)]
                        current_delta = (pre_a[current_j] - pre_b[current_j]) - best_delta_i
                        # Check if a and b are present in the substring i to j (current_j -k to current_j-1)
                        start_i = current_j - k
                        if start_i < 0:
                            start_i = 0
                        a_count = pre_a[current_j] - pre_a[start_i]
                        b_count = pre_b[current_j] - pre_b[start_i]
                        if a_count > 0 and b_count > 0:
                            if current_delta > max_diff:
                                max_diff = current_delta
        return max_diff if max_diff != -float('inf') else -1
