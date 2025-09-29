class Solution(object):
    def minimumWeight(self, edges, queries):
        """
        :type edges: List[List[int]]
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        n = max(max(u, v) for u, v, _ in edges) + 1
        
        # Build the adjacency list
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        
        # Choose node 0 as root
        root = 0
        
        # Calculate depth, parent, and distance from root for each node
        depth = [0] * n
        parent = [[-1] * 20 for _ in range(n)]  # For binary lifting
        distance = [0] * n  # Distance from root to node
        
        def dfs(node, prev, dist, d):
            parent[node][0] = prev
            depth[node] = d
            distance[node] = dist
            
            for neighbor, weight in graph[node]:
                if neighbor != prev:
                    dfs(neighbor, node, dist + weight, d + 1)
        
        dfs(root, -1, 0, 0)
        
        # Precompute ancestors for binary lifting
        for j in range(1, 20):
            for i in range(n):
                if parent[i][j-1] != -1:
                    parent[i][j] = parent[parent[i][j-1]][j-1]
        
        # Function to find LCA using binary lifting
        def lca(u, v):
            # Make sure u is deeper
            if depth[u] < depth[v]:
                u, v = v, u
                
            # Bring u and v to the same depth
            diff = depth[u] - depth[v]
            for j in range(19, -1, -1):
                if diff & (1 << j):
                    u = parent[u][j]
            
            if u == v:
                return u
            
            # Find the LCA
            for j in range(19, -1, -1):
                if parent[u][j] != parent[v][j]:
                    u = parent[u][j]
                    v = parent[v][j]
            
            return parent[u][0]
        
        # Function to calculate distance between two nodes
        def calc_distance(u, v):
            ancestor = lca(u, v)
            return distance[u] + distance[v] - 2 * distance[ancestor]
        
        # Process queries
        results = []
        for src1, src2, dest in queries:
            # Calculate the minimum subtree weight using the formula
            # (d(src1, src2) + d(src2, dest) + d(dest, src1)) / 2
            d_src1_src2 = calc_distance(src1, src2)
            d_src2_dest = calc_distance(src2, dest)
            d_dest_src1 = calc_distance(dest, src1)
            
            min_weight = (d_src1_src2 + d_src2_dest + d_dest_src1) // 2
            results.append(min_weight)
        
        return results