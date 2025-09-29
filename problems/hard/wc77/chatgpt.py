class Solution:
    def minimumWeight(self, edges, queries):
        from collections import defaultdict
        import sys
        sys.setrecursionlimit(1 << 20)

        n = len(edges) + 1
        tree = defaultdict(list)
        for u, v, w in edges:
            tree[u].append((v, w))
            tree[v].append((u, w))

        LOG = 17
        up = [[-1] * LOG for _ in range(n)]
        depth = [0] * n
        dist_to_root = [0] * n  # distance from root to node

        def dfs(u, parent):
            for v, w in tree[u]:
                if v == parent:
                    continue
                up[v][0] = u
                depth[v] = depth[u] + 1
                dist_to_root[v] = dist_to_root[u] + w
                dfs(v, u)

        dfs(0, -1)

        for j in range(1, LOG):
            for i in range(n):
                if up[i][j - 1] != -1:
                    up[i][j] = up[up[i][j - 1]][j - 1]

        def lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            for j in reversed(range(LOG)):
                if up[u][j] != -1 and depth[up[u][j]] >= depth[v]:
                    u = up[u][j]
            if u == v:
                return u
            for j in reversed(range(LOG)):
                if up[u][j] != -1 and up[u][j] != up[v][j]:
                    u = up[u][j]
                    v = up[v][j]
            return up[u][0]

        def dist(u, v):
            ancestor = lca(u, v)
            return dist_to_root[u] + dist_to_root[v] - 2 * dist_to_root[ancestor]

        result = []
        for a, b, c in queries:
            total = (dist(a, b) + dist(b, c) + dist(c, a)) // 2
            result.append(total)
        return result
