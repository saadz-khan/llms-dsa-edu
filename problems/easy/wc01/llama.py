from typing import List


class Solution(object):
    def numberOfComponents(self, properties, k):
        """
        :type properties: List[List[int]]
        :type k: int
        :rtype: int
        """
        def intersect(a, b):
            """Return the number of distinct integers common to both arrays."""
            return len(set(a) & set(b))


        n = len(properties)
        graph = [[] for _ in range(n)]


        for i in range(n):
            for j in range(i + 1, n):
                if intersect(properties[i], properties[j]) >= k:
                    graph[i].append(j)
                    graph[j].append(i)


        visited = [False] * n
        components = 0


        for i in range(n):
            if not visited[i]:
                self.dfs(graph, visited, i)
                components += 1


        return components


    def dfs(self, graph, visited, node):
        """Perform a depth-first search from the given node."""
        visited[node] = True
        for neighbor in graph[node]:
            if not visited[neighbor]:
                self.dfs(graph, visited, neighbor)
