from collections import defaultdict, deque

class Solution:
    def minMaxWeight(self, n: int, edges: List[List[int]], threshold: int) -> int:
        # Sort edges by weight
        sorted_edges = sorted(edges, key=lambda x: x[2])
        
        # Binary search on the maximum edge weight
        left, right = 1, max(edge[2] for edge in edges)
        result = -1
        
        while left <= right:
            mid = (left + right) // 2
            if self.is_possible(n, sorted_edges, threshold, mid):
                result = mid
                right = mid - 1  # Try to find a smaller maximum weight
            else:
                left = mid + 1  # Need to allow larger weights
                
        return result
    
    def is_possible(self, n, sorted_edges, threshold, max_weight):
        # Build graph with edges of weight <= max_weight
        graph = defaultdict(list)
        rev_graph = defaultdict(list)
        outgoing_count = defaultdict(int)
        
        for src, dest, weight in sorted_edges:
            if weight <= max_weight:
                # Don't add edges that would exceed threshold
                if outgoing_count[src] < threshold:
                    graph[src].append(dest)
                    rev_graph[dest].append(src)
                    outgoing_count[src] += 1
        
        # Check if all nodes can reach node 0
        # First, find all nodes reachable from 0
        can_reach_from_0 = set()
        queue = deque([0])
        can_reach_from_0.add(0)
        
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in can_reach_from_0:
                    can_reach_from_0.add(neighbor)
                    queue.append(neighbor)
        
        # Then, find all nodes that can reach 0
        can_reach_0 = set()
        queue = deque([0])
        can_reach_0.add(0)
        
        while queue:
            node = queue.popleft()
            for prev in rev_graph[node]:
                if prev not in can_reach_0:
                    can_reach_0.add(prev)
                    queue.append(prev)
        
        # Check if all nodes can reach 0
        return len(can_reach_0) == n