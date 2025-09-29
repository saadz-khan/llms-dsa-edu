import collections

class Solution(object):
    def minimumWeight(self, edges, queries):
        n = len(edges) + 1
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        
        depth = [-1] * n
        dist0 = [0] * n
        parent0 = [-1] * n
        queue = collections.deque([0])
        depth[0] = 0
        while queue:
            u = queue.popleft()
            for v, w in graph[u]:
                if depth[v] == -1:
                    depth[v] = depth[u] + 1
                    dist0[v] = dist0[u] + w
                    parent0[v] = u
                    queue.append(v)
        
        LOG = (n).bit_length()
        up = [[-1] * n for _ in range(LOG)]
        
        for i in range(n):
            up[0][i] = parent0[i]
        
        for k in range(1, LOG):
            for i in range(n):
                if up[k-1][i] != -1:
                    up[k][i] = up[k-1][ up[k-1][i] ]
                else:
                    up[k][i] = -1
        
        def lca(a, b):
            if depth[a] < depth[b]:
                a, b = b, a
            for i in range(LOG-1, -1, -1):
                if up[i][a] != -1 and depth[up[i][a]] >= depth[b]:
                    a = up[i][a]
            if a == b:
                return a
            for i in range(LOG-1, -1, -1):
                a_anc = up[i][a]
                b_anc = up[i][b]
                if a_anc != -1 and b_anc != -1 and a_anc != b_anc:
                    a = a_anc
                    b = b_anc
            return up[0][a]
        
        res = []
        for src1, src2, dest in queries:
            A = lca(src1, dest)
            B = lca(src2, dest)
            C = lca(src1, src2)
            dA = depth[A]
            dB = depth[B]
            dC = depth[C]
            M = A
            if dB > dA:
                M = B
            if dC > depth[M]:
                M = C
            dist_src1_dest = dist0[src1] + dist0[dest] - 2 * dist0[A]
            dist_src2_dest = dist0[src2] + dist0[dest] - 2 * dist0[B]
            L = lca(M, dest)
            dist_M_dest = dist0[M] + dist0[dest] - 2 * dist0[L]
            total = dist_src1_dest + dist_src2_dest - dist_M_dest
            res.append(total)
        
        return res
