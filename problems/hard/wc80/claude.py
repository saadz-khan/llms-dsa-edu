class Solution(object):
    def maxScore(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: int
        """
        # Build the adjacency list
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        # Find nodes with degree 1 (endpoints)
        endpoints = []
        for i in range(n):
            if len(graph[i]) == 1:
                endpoints.append(i)
        
        # Find the path or cycle
        start = endpoints[0] if endpoints else 0
        path = []
        visited = [False] * n
        
        def dfs(node):
            visited[node] = True
            path.append(node)
            for neighbor in graph[node]:
                if not visited[neighbor]:
                    dfs(neighbor)
        
        dfs(start)
        
        # Initialize values array
        values = [0] * n
        
        if len(endpoints) == 2:  # It's a path
            # For paths, we want to assign values to maximize edge products
            # Based on examples, the optimal pattern is to assign values
            # that create pairs of high*high and low*low
            
            # For example, with n=4: [1,3,4,2] gives edges with products 3, 12, 8
            # With n=6: [1,5,6,4,3,2] gives edges with products 5, 30, 24, 12, 6
            
            # Place smallest value (1) at the start
            values[path[0]] = 1
            
            # For the rest of the path, assign values in a way that
            # places large values together and small values together
            
            # Different approach: assign values in this specific order:
            # [1, n-1, n, n-2, n-3, ..., 3, 2]
            values[path[1]] = n - 1  # Second highest value
            values[path[2]] = n      # Highest value
            
            # Assign remaining values in decreasing order
            current = n - 2
            for i in range(3, len(path)):
                values[path[i]] = current
                current -= 1
        else:  # It's a cycle
            # For cycles, we need a different approach
            # Based on example 2, we want a pattern like [1,2,4,6,5,3] for n=6
            # This creates edges with products: 2, 8, 24, 30, 15, 3
            
            # Assign alternating values
            small = 1
            large = n
            
            for i in range(len(path)):
                if i % 2 == 0:
                    values[path[i]] = small
                    small += 1
                else:
                    values[path[i]] = large
                    large -= 1
        
        # Calculate the score
        score = 0
        for a, b in edges:
            score += values[a] * values[b]
        
        return score