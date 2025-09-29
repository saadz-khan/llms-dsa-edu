class Solution(object):
    def maxScore(self, n, edges):
        m = len(edges)
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
            
        if m == n - 1:  # Path graph
            # Find an endpoint (degree 1)
            start = None
            for i in range(n):
                if len(graph[i]) == 1:
                    start = i
                    break
            # Reconstruct the chain order
            order = []
            cur = start
            prev = -1
            while len(order) < n:
                order.append(cur)
                for nxt in graph[cur]:
                    if nxt == prev:
                        continue
                    prev = cur
                    cur = nxt
                    break
            # Assign values
            values = [0] * n
            # Endpoints get 1 and 2
            values[order[0]] = 1
            values[order[-1]] = 2
            L = n - 2
            if L > 0:
                # Internal numbers: 3 to n
                internal_arr = list(range(3, n + 1))
                res_internal = [0] * L
                left = 0
                right = L - 1
                for i in range(L):
                    if i % 2 == 0:
                        res_internal[left] = internal_arr[i]
                        left += 1
                    else:
                        res_internal[right] = internal_arr[i]
                        right -= 1
                # Assign internal nodes
                for i in range(1, n - 1):
                    values[order[i]] = res_internal[i - 1]
            # Calculate score
            score = 0
            for i in range(n - 1):
                u = order[i]
                v = order[i + 1]
                score += values[u] * values[v]
            return score
            
        elif m == n:  # Cycle graph
            import heapq
            mult = [0] * n  # Multiplier for each node
            heap = []
            for i in range(n):
                heapq.heappush(heap, (0, i))  # (negated multiplier, node)
            assigned = [0] * n  # 0 means not assigned
            # Assign numbers from n down to 1
            for num in range(n, 0, -1):
                while True:
                    neg_mult, node = heapq.heappop(heap)
                    real_mult = -neg_mult
                    # Skip if assigned or outdated
                    if assigned[node] != 0:
                        continue
                    if real_mult != mult[node]:
                        continue
                    break
                assigned[node] = num
                # Update neighbors
                for neighbor in graph[node]:
                    if assigned[neighbor] == 0:
                        mult[neighbor] += num
                        heapq.heappush(heap, (-mult[neighbor], neighbor))
            # Calculate score from edges
            score = 0
            for a, b in edges:
                score += assigned[a] * assigned[b]
            return score
