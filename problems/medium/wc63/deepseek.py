import heapq
from typing import List
from collections import defaultdict, deque

class Solution:
    def minMaxWeight(self, n: int, edges: List[List[int]], threshold: int) -> int:
        # Reverse the graph edges
        reversed_edges = defaultdict(list)
        for a, b, w in edges:
            reversed_edges[b].append((a, w))
        
        # Binary search on the maximum edge weight
        left = 1
        right = max(w for _, _, w in edges)
        answer = -1
        
        while left <= right:
            mid = (left + right) // 2
            # Check if all nodes can reach 0 with max edge weight <= mid and threshold
            if self.can_reach(n, reversed_edges, mid, threshold):
                answer = mid
                right = mid - 1
            else:
                left = mid + 1
        return answer
    
    def can_reach(self, n, reversed_edges, max_weight, threshold):
        # BFS from node 0 in the reversed graph with edges <= max_weight
        # Ensure each node has <= threshold outgoing edges in the original graph
        # So in reversed graph, each node has <= threshold incoming edges
        # We need to select edges such that in the original graph, each node has <= threshold outgoing edges
        
        # We'll use a modified BFS where we count the number of edges selected for each node
        outgoing_count = [0] * n
        visited = [False] * n
        queue = deque()
        queue.append(0)
        visited[0] = True
        total_visited = 1
        
        while queue:
            node = queue.popleft()
            for neighbor, weight in reversed_edges.get(node, []):
                if weight > max_weight:
                    continue
                if outgoing_count[neighbor] >= threshold:
                    continue
                if not visited[neighbor]:
                    visited[neighbor] = True
                    total_visited += 1
                    queue.append(neighbor)
                outgoing_count[neighbor] += 1
        
        return total_visited == n
