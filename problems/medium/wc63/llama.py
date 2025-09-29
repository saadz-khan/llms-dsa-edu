from typing import List

class Solution:
    def minMaxWeight(self, n: int, edges: List[List[int]], threshold: int) -> int:
        # Create adjacency list representation of the inverted graph
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[v].append((u, w))

        # Binary search for the minimum maximum weight
        low, high = 0, 10**6
        while low < high:
            mid = (low + high) // 2
            if self.can_reach(graph, threshold, mid):
                high = mid
            else:
                low = mid + 1

        return -1 if low == 10**6 else low

    def can_reach(self, graph, threshold, max_weight):
        # Initialize degree of each node
        degree = [0] * len(graph)
        visited = [False] * len(graph)
        stack = [0]
        visited[0] = True

        # Perform DFS
        while stack:
            node = stack.pop()
            for neighbor, weight in graph[node]:
                if not visited[neighbor] and weight <= max_weight and degree[neighbor] < threshold:
                    visited[neighbor] = True
                    degree[neighbor] += 1
                    stack.append(neighbor)

        # Check if all nodes can reach node 0
        return all(visited)
