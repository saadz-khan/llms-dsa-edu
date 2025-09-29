from typing import List
from collections import defaultdict

class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        # Step 1: Build the adjacency list representation of the tree
        graph = defaultdict(list)
        for u, v, length in edges:
            graph[u].append((v, length))
            graph[v].append((u, length))

        # Step 2: DFS helper function to track the longest path
        def dfs(node: int, parent: int, path_values: set, current_length: int, current_nodes: int) -> (int, int):
            max_length = current_length
            min_nodes = current_nodes

            for neighbor, weight in graph[node]:
                if neighbor == parent:
                    continue  # Avoid going back to the parent
                
                # Skip if the value at this node is already in the path
                if nums[neighbor] in path_values:
                    continue
                
                # Include the current node value in the path set
                path_values.add(nums[neighbor])

                # Perform DFS on the neighbor
                new_length, new_nodes = dfs(neighbor, node, path_values, current_length + weight, current_nodes + 1)

                # Backtrack
                path_values.remove(nums[neighbor])

                # Update the best result if needed
                if new_length > max_length:
                    max_length = new_length
                    min_nodes = new_nodes
                elif new_length == max_length:
                    min_nodes = min(min_nodes, new_nodes)

            return max_length, min_nodes

        # Step 3: Run DFS from the root node (node 0) and track the longest special path
        path_values = {nums[0]}  # Set containing the value of the root node
        result_length, result_nodes = dfs(0, -1, path_values, 0, 1)

        return [result_length, result_nodes]
