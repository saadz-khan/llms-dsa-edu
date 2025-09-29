import bisect
import heapq


class Solution(object):
    def findMaxSum(self, nums1, nums2, k):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :type k: int
        :rtype: List[int]
        """
        n = len(nums1)
        sorted_pairs = sorted(zip(nums1, nums2), key=lambda x: x[0])
        sorted_a = [pair[0] for pair in sorted_pairs]
        sorted_b = [pair[1] for pair in sorted_pairs]
        
        prefix_sums = [0]
        heap = []
        sum_so_far = 0
        
        for b in sorted_b:
            if len(heap) < k:
                heapq.heappush(heap, b)
                sum_so_far += b
            else:
                if k > 0 and b > heap[0]:
                    sum_so_far += (b - heapq.heappop(heap))
                    heapq.heappush(heap, b)
            prefix_sums.append(sum_so_far)
        
        answer = []
        for x in nums1:
            m = bisect.bisect_left(sorted_a, x)
            answer.append(prefix_sums[m] if m <= len(prefix_sums) else 0)
        
        return answer
