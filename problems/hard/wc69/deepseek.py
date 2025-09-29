class Solution(object):
    def maximumCount(self, nums, queries):
        n = len(nums)
        max_val = 100000
        is_prime = [True] * (max_val+1)
        is_prime[0] = False
        is_prime[1] = False
        sqrt_max_val = int(math.sqrt(max_val))
        for i in range(2, sqrt_max_val + 1):
            if is_prime[i]:
                for j in range(i*i, max_val+1, i):
                    is_prime[j] = False
        
        distinct_count = 0
        freq = [0] * (max_val+1)
        min_heap = [[] for _ in range(max_val+1)]
        max_heap = [[] for _ in range(max_val+1)]
        deleted = [set() for _ in range(max_val+1)]
        active_interval = [None] * (max_val+1)
        arr = nums[:]
        
        seg_tree = SegmentTree(n)
        
        for i in range(n):
            num = arr[i]
            if num <= max_val and is_prime[num]:
                heapq.heappush(min_heap[num], i)
                heapq.heappush(max_heap[num], -i)
                freq[num] += 1
                if freq[num] == 1:
                    distinct_count += 1
        
        def get_min(heap, deleted_set):
            while heap:
                top = heap[0]
                if top in deleted_set:
                    heapq.heappop(heap)
                else:
                    return top
            return None
        
        def get_max(heap, deleted_set):
            while heap:
                top_neg = heap[0]
                top = -top_neg
                if top in deleted_set:
                    heapq.heappop(heap)
                else:
                    return top
            return None
        
        for p in range(1, max_val+1):
            if freq[p] > 0:
                min_val = get_min(min_heap[p], deleted[p])
                max_val_here = get_max(max_heap[p], deleted[p])
                if min_val is not None and max_val_here is not None and min_val < max_val_here:
                    active_interval[p] = (min_val, max_val_here)
                    l0 = min_val + 1
                    r0 = max_val_here
                    if l0 <= r0:
                        seg_tree.update_range(l0, r0, 1)
        
        res = []
        for query in queries:
            idx, val = query
            old_val = arr[idx]
            if old_val == val:
                max_f = seg_tree.query_range(1, n-1)
                if max_f < 0:
                    max_f = 0
                res.append(distinct_count + max_f)
                continue
            
            if old_val <= max_val and is_prime[old_val]:
                p = old_val
                deleted[p].add(idx)
                freq[p] -= 1
                if freq[p] == 0:
                    distinct_count -= 1
                
                if active_interval[p] is not None:
                    min_val_old, max_val_old = active_interval[p]
                    l_old = min_val_old + 1
                    r_old = max_val_old
                    if l_old <= r_old:
                        seg_tree.update_range(l_old, r_old, -1)
                
                min_val_new = get_min(min_heap[p], deleted[p])
                max_val_new = get_max(max_heap[p], deleted[p])
                
                if min_val_new is not None and max_val_new is not None and min_val_new < max_val_new:
                    active_interval[p] = (min_val_new, max_val_new)
                    l_new = min_val_new + 1
                    r_new = max_val_new
                    if l_new <= r_new:
                        seg_tree.update_range(l_new, r_new, 1)
                else:
                    active_interval[p] = None
            
            if val <= max_val and is_prime[val]:
                q = val
                heapq.heappush(min_heap[q], idx)
                heapq.heappush(max_heap[q], -idx)
                if idx in deleted[q]:
                    deleted[q].remove(idx)
                freq[q] += 1
                if freq[q] == 1:
                    distinct_count += 1
                
                if active_interval[q] is not None:
                    min_val_old, max_val_old = active_interval[q]
                    l_old = min_val_old + 1
                    r_old = max_val_old
                    if l_old <= r_old:
                        seg_tree.update_range(l_old, r_old, -1)
                
                min_val_new = get_min(min_heap[q], deleted[q])
                max_val_new = get_max(max_heap[q], deleted[q])
                
                if min_val_new is not None and max_val_new is not None and min_val_new < max_val_new:
                    active_interval[q] = (min_val_new, max_val_new)
                    l_new = min_val_new + 1
                    r_new = max_val_new
                    if l_new <= r_new:
                        seg_tree.update_range(l_new, r_new, 1)
                else:
                    active_interval[q] = None
            
            arr[idx] = val
            max_f = seg_tree.query_range(1, n-1)
            if max_f < 0:
                max_f = 0
            res.append(distinct_count + max_f)
        
        return res
