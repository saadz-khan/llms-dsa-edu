class Solution(object):
    def minimumWeight(self, edges, queries):
        """
        :type edges: List[List[int]]
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        n = len(edges) + 1
        graph = [[] for _ in range(n)]
        
        # Build the graph
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        
        # Initialize variables for binary lifting
        log_n = 0
        while (1 << log_n) <= n:
            log_n += 1
        
        parent = [[-1] * n for _ in range(log_n)]
        depth = [0] * n
        distance = [0] * n
        
        # Perform DFS to calculate depth and distance
        stack = [(0, -1)]
        while stack:
            node, par = stack.pop()
            for neighbor, weight in graph[node]:
                if neighbor != par:
                    parent[0][neighbor] = node
                    depth[neighbor] = depth[node] + 1
                    distance[neighbor] = distance[node] + weight
                    stack.append((neighbor, node))
        
        # Calculate parent information using binary lifting
        for k in range(1, log_n):
            for i in range(n):
                if parent[k - 1][i] != -1:
                    parent[k][i] = parent[k - 1][parent[k - 1][i]]
        
        # Function to find LCA using binary lifting
        def lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            diff = depth[u] - depth[v]
            for k in range(log_n):
                if diff & (1 << k):
                    u = parent[k][u]
            if u == v:
                return u
            for k in range(log_n - 1, -1, -1):
                if parent[k][u] != parent[k][v]:
                    u = parent[k][u]
                    v = parent[k][v]
            return parent[0][u]
        
        # Function to calculate distance between two nodes
        def dist(u, v):
            return distance[u] + distance[v] - 2 * distance[lca(u, v)]
        
        # Process queries
        result = []
        for src1, src2, dest in queries:
            d1 = dist(src1, src2)
            d2 = dist(src2, dest)
            d3 = dist(dest, src1)
            result.append((d1 + d2 + d3) // 2)
        
        return result
