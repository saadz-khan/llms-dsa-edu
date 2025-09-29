class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        n = len(nums)
        
        # Build adjacency list
        graph = [[] for _ in range(n)]
        for u, v, length in edges:
            graph[u].append((v, length))
            graph[v].append((u, length))
        
        # Result tracking
        max_path_length = 0
        min_nodes_count = float('inf')
        
        # Use a simpler path tracking approach - array of booleans
        # This is more memory efficient than a set or bitmap
        path_values = [False] * 50001  # Based on constraint
        
        def dfs(node, parent, path_length, node_count):
            nonlocal max_path_length, min_nodes_count
            
            # Check if value is already in path
            if path_values[nums[node]]:
                return
            
            # Add value to path
            path_values[nums[node]] = True
            node_count += 1
            
            # Check if this path is better than current best
            if path_length > max_path_length:
                max_path_length = path_length
                min_nodes_count = node_count
            elif path_length == max_path_length:
                min_nodes_count = min(min_nodes_count, node_count)
            
            # Try to extend through neighbors (only downward)
            for neighbor, length in graph[node]:
                if neighbor != parent:
                    dfs(neighbor, node, path_length + length, node_count)
            
            # Remove value from path before backtracking
            path_values[nums[node]] = False
        
        # Try each node as starting point
        for start_node in range(n):
            dfs(start_node, -1, 0, 0)
        
        return [max_path_length, min_nodes_count]