class Solution(object):
    def numberOfComponents(self, properties, k):
        """
        :type properties: List[List[int]]
        :type k: int
        :rtype: int
        """
        n = len(properties)
        if n == 0:
            return 0
        
        # Precompute bitmasks for each row's unique elements
        masks = []
        for row in properties:
            unique = set(row)
            mask = 0
            for num in unique:
                mask |= 1 << (num - 1)  # Convert number to 0-based bit position
            masks.append(mask)
        
        # DSU (Union-Find) with path compression and union by rank
        parent = list(range(n))
        rank = [0] * n
        
        def find(u):
            while parent[u] != u:
                parent[u] = parent[parent[u]]  # Path compression by halving
                u = parent[u]
            return u
        
        def union(u, v):
            u_root = find(u)
            v_root = find(v)
            if u_root == v_root:
                return
            # Union by rank
            if rank[u_root] < rank[v_root]:
                parent[u_root] = v_root
            else:
                parent[v_root] = u_root
                if rank[u_root] == rank[v_root]:
                    rank[u_root] += 1
        
        # Check all pairs of nodes
        for i in range(n):
            for j in range(i + 1, n):
                common_bits = bin(masks[i] & masks[j]).count('1')
                if common_bits >= k:
                    union(i, j)
        
        # Determine the number of unique roots (connected components)
        components = set()
        for x in range(n):
            components.add(find(x))
        
        return len(components)