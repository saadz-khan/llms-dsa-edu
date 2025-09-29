class Solution(object):
    def numberOfComponents(self, properties, k):
        """
        :type properties: List[List[int]]
        :type k: int
        :rtype: int
        """
        n = len(properties)
        
        # Convert input arrays to sets for faster intersection operations
        prop_sets = [set(prop) for prop in properties]
        
        # Build adjacency list representation of the graph
        graph = [[] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                # Calculate intersection size
                intersection_size = len(prop_sets[i] & prop_sets[j])
                
                # Add edge if intersection size is at least k
                if intersection_size >= k:
                    graph[i].append(j)
                    graph[j].append(i)
        
        # DFS to find connected components
        visited = [False] * n
        component_count = 0
        
        def dfs(node):
            visited[node] = True
            for neighbor in graph[node]:
                if not visited[neighbor]:
                    dfs(neighbor)
        
        # Count connected components
        for i in range(n):
            if not visited[i]:
                component_count += 1
                dfs(i)
                
        return component_count