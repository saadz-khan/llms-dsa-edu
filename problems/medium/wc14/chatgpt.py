import heapq
from collections import defaultdict

class Solution(object):
    def findMaxSum(self, nums1, nums2, k):
        n = len(nums1)
        answer = [0] * n

        # Step 1: Prepare indexed list
        indexed = list(enumerate(zip(nums1, nums2)))
        indexed.sort(key=lambda x: x[1][0])  # sort by nums1

        max_k_heap = []
        sum_k = 0
        i = 0

        while i < n:
            # Current group value
            curr_val = indexed[i][1][0]

            # Step 2: Identify the entire group where nums1 == curr_val
            j = i
            while j < n and indexed[j][1][0] == curr_val:
                j += 1

            # Step 3: For all indices in this group, assign current sum_k
            for idx in range(i, j):
                original_index = indexed[idx][0]
                answer[original_index] = sum_k

            # Step 4: Only now add their nums2 values to the heap
            for idx in range(i, j):
                val2 = indexed[idx][1][1]
                heapq.heappush(max_k_heap, val2)
                sum_k += val2
                if len(max_k_heap) > k:
                    removed = heapq.heappop(max_k_heap)
                    sum_k -= removed

            i = j  # move to the next group

        return answer
