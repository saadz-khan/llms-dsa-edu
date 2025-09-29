import heapq

class Solution(object):
    def minimumPairRemoval(self, nums):
        n = len(nums)
        left = [i - 1 for i in range(n)]
        right = [i + 1 for i in range(n)]
        pq = [(nums[i] + nums[i + 1], i, i + 1) for i in range(n - 1)]
        heapq.heapify(pq)
        removed = set()
        res = 0
        while pq:
            val, i, j = heapq.heappop(pq)
            if i in removed or j in removed:
                continue
            li = left[i]
            rj = right[j]
            if li >= 0 and rj < n and nums[li] > nums[rj]:
                res += 1
                removed.add(i)
                removed.add(j)
                if li >= 0:
                    right[li] = rj
                if rj < n:
                    left[rj] = li
                if li >= 0 and rj < n:
                    heapq.heappush(pq, (nums[li] + nums[rj], li, rj))
            else:
                break
        return res
