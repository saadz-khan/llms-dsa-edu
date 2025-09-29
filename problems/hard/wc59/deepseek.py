from collections import defaultdict

class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        # Build the tree adjacency list
        tree = defaultdict(list)
        for u, v, length in edges:
            tree[u].append((v, length))
            tree[v].append((u, length))
        
        max_length = 0
        min_nodes = float('inf')
        
        # Stack elements: (node, parent, current_length, current_nodes, seen_values)
        stack = [(0, -1, 0, 0, set())]
        
        while stack:
            node, parent, current_length, current_nodes, seen = stack.pop()
            
            if nums[node] in seen:
                # Path cannot be extended further
                if current_length > max_length:
                    max_length = current_length
                    min_nodes = current_nodes
                elif current_length == max_length:
                    if current_nodes < min_nodes:
                        min_nodes = current_nodes
                continue
            
            new_seen = seen.copy()
            new_seen.add(nums[node])
            new_nodes = current_nodes + 1
            
            # Path can end here (single node path has length 0)
            path_length = current_length
            if path_length > max_length:
                max_length = path_length
                min_nodes = new_nodes
            elif path_length == max_length:
                if new_nodes < min_nodes:
                    min_nodes = new_nodes
            
            # Explore children
            for neighbor, length in tree[node]:
                if neighbor != parent:
                    stack.append((neighbor, node, current_length + length, new_nodes, new_seen))
        
        return [max_length, min_nodes]
