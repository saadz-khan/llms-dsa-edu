import heapq

class Solution(object):
    def minimumPairRemoval(self, nums):
        n = len(nums)
        if n <= 1:
            return 0
        
        next_ptr = list(range(1, n)) + [-1]
        prev_ptr = [-1] + list(range(n-1))
        values = list(nums)
        alive = [True] * n
        
        decreasing_count = 0
        for i in range(n-1):
            if values[i] > values[i+1]:
                decreasing_count += 1
        if decreasing_count == 0:
            return 0
        
        heap = []
        for i in range(n-1):
            heapq.heappush(heap, (values[i] + values[i+1], i, i+1))
        
        operations = 0
        while heap and decreasing_count > 0:
            s, i, j = heapq.heappop(heap)
            if not alive[i] or not alive[j] or next_ptr[i] != j or prev_ptr[j] != i or s != values[i] + values[j]:
                continue
                
            operations += 1
            old_i = values[i]
            old_j = values[j]
            values[i] = old_i + old_j
            alive[j] = False
            
            A = prev_ptr[i]
            D = next_ptr[j]
            next_ptr[i] = D
            if D != -1:
                prev_ptr[D] = i
            
            if A != -1:
                if values[A] > old_i:
                    decreasing_count -= 1
            if old_i > old_j:
                decreasing_count -= 1
            if D != -1:
                if old_j > values[D]:
                    decreasing_count -= 1
            
            if A != -1:
                if values[A] > values[i]:
                    decreasing_count += 1
            if D != -1:
                if values[i] > values[D]:
                    decreasing_count += 1
            
            if decreasing_count == 0:
                break
                
            if A != -1:
                heapq.heappush(heap, (values[A] + values[i], A, i))
            if D != -1:
                heapq.heappush(heap, (values[i] + values[D], i, D))
                
        return operations
