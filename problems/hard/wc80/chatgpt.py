from collections import defaultdict, deque

class Solution(object):
    def maxScore(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: int
        """
        # Step 1: Build graph
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        # Step 2: Find start node (degree 1 for path, or any node for cycle)
        start = -1
        for i in range(n):
            if len(graph[i]) == 1:
                start = i
                break
        if start == -1:
            start = 0  # All degrees == 2 → it's a cycle

        # Step 3: Iterative DFS to collect node order
        visited = [False] * n
        order = []
        stack = [(start, -1)]

        while stack:
            node, parent = stack.pop()
            if visited[node]:
                continue
            visited[node] = True
            order.append(node)
            for neighbor in graph[node]:
                if neighbor != parent:
                    stack.append((neighbor, node))

        # Step 4: Assign values using greedy strategy
        values = list(range(1, n + 1))
        values.sort()
        result = [0] * n
        l, r = 0, len(order) - 1
        for i in range(n):
            if i % 2 == 0:
                result[order[l]] = values[i]
                l += 1
            else:
                result[order[r]] = values[i]
                r -= 1

        # Step 5: Compute score
        total = 0
        for u, v in edges:
            total += result[u] * result[v]
        return total
