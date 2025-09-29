class Solution(object):
    def maxScore(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: int
        """
        graph = [[] for _ in range(n)]
        degree = [0] * n
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
            degree[u] += 1
            degree[v] += 1

        queue = [i for i in range(n) if degree[i] == 1]
        values = [0] * n
        labels = list(range(1, n + 1))

        if len(queue) == 2:
            # Path
            left, right = 0, n - 1
            while queue:
                node = queue.pop(0)
                if left < right:
                    values[node] = labels[left]
                    left += 1
                else:
                    values[node] = labels[right]
                    right -= 1
                for neighbor in graph[node]:
                    degree[neighbor] -= 1
                    if degree[neighbor] == 1:
                        queue.append(neighbor)
        else:
            # Cycle
            labels.sort(reverse=True)
            max_node = labels[:n // 2]
            min_node = labels[n // 2:]
            min_node.sort()
            labels = []
            for m, mi in zip(max_node, min_node):
                labels.append(m)
                labels.append(mi)
            if n % 2 == 1:
                labels.append(max_node[-1])
            node = 0
            visited = set()
            values[node] = labels[0]
            visited.add(node)
            current_index = 1
            while len(visited) < n:
                for neighbor in graph[node]:
                    if neighbor not in visited:
                        node = neighbor
                        values[node] = labels[current_index]
                        current_index += 1
                        visited.add(node)
                        break

        # Calculate the maximum score
        max_score = 0
        for u, v in edges:
            max_score += values[u] * values[v]

        return max_score
