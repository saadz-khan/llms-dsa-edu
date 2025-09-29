from typing import List

class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        n = len(nums)
        graph = [[] for _ in range(n)]
        
        # Build the graph
        for u, v, length in edges:
            graph[u].append((v, length))
            graph[v].append((u, length))
        
        # Initialize variables to track the longest special path and its node count
        max_length = 0
        min_nodes = float('inf')
        
        # Perform DFS with prefix sums
        def dfs(node: int, parent: int, path: List[int]) -> None:
            nonlocal max_length, min_nodes
            
            # Update the maximum length and minimum nodes if a longer special path is found
            if len(path) > max_length:
                max_length = len(path)
                min_nodes = 1
            elif len(path) == max_length:
                min_nodes = min(min_nodes, 1)
            
            # Explore neighboring nodes
            for neighbor, _ in graph[node]:
                if neighbor != parent and nums[neighbor] not in path:
                    dfs(neighbor, node, path + [nums[neighbor]])
        
        # Start DFS from each node to consider all possible paths
        def dfs_wrapper(node: int) -> None:
            dfs(node, -1, [nums[node]])
        
        for i in range(n):
            dfs_wrapper(i)
        
        # Calculate the longest special path length
        longest_path_length = 0
        for u, v, length in edges:
            if nums[u] != nums[v]:
                longest_path_length = max(longest_path_length, length)
        
        # Find the longest special path
        max_path_length = 0
        for i in range(n):
            visited = set()
            stack = [(i, [nums[i]], 0)]
            while stack:
                node, path, path_length = stack.pop()
                if len(path) > max_path_length:
                    max_path_length = len(path)
                for neighbor, length in graph[node]:
                    if neighbor not in visited and nums[neighbor] not in path:
                        visited.add(neighbor)
                        stack.append((neighbor, path + [nums[neighbor]], path_length + length))
        
        return [max_path_length * 2 - 1 if max_path_length > 1 else 0, min_nodes]
