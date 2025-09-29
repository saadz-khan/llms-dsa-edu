class Solution(object):
    def numberOfComponents(self, properties, k):
        """
        :type properties: List[List[int]]
        :type k: int
        :rtype: int
        """
        from collections import defaultdict, deque

        n = len(properties)
        # Step 1: Preprocess each list into a set for O(1) lookups
        sets = [set(p) for p in properties]

        # Step 2: Build the graph using adjacency list
        graph = defaultdict(list)

        for i in range(n):
            for j in range(i + 1, n):
                # Count the number of distinct common integers
                if len(sets[i].intersection(sets[j])) >= k:
                    graph[i].append(j)
                    graph[j].append(i)

        # Step 3: Count connected components using BFS
        visited = [False] * n
        components = 0

        def bfs(start):
            queue = deque([start])
            visited[start] = True
            while queue:
                node = queue.popleft()
                for neighbor in graph[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        queue.append(neighbor)

        for i in range(n):
            if not visited[i]:
                components += 1
                bfs(i)

        return components
