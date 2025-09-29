import heapq
from collections import defaultdict


# ------------------------------------------------------------
# Lazy segment tree: range-add   |   global-max query
# ------------------------------------------------------------
class SegmentTree:
    def __init__(self, size):
        self.N   = size                        # indices 1 … N
        self.val = [0] * (size * 4)            # node max
        self.lz  = [0] * (size * 4)            # lazy add

    # ---------- internal helpers ----------
    def _push(self, node, l, r):
        if self.lz[node]:
            self.val[node] += self.lz[node]
            if l != r:                         # not a leaf
                self.lz[node * 2]     += self.lz[node]
                self.lz[node * 2 + 1] += self.lz[node]
            self.lz[node] = 0

    def _upd(self, node, l, r, ql, qr, delta):
        self._push(node, l, r)
        if qr < l or r < ql:                   # disjoint
            return
        if ql <= l and r <= qr:                # fully inside
            self.lz[node] += delta
            self._push(node, l, r)
            return
        mid = (l + r) // 2
        self._upd(node * 2,     l,     mid, ql, qr, delta)
        self._upd(node * 2 + 1, mid + 1, r, ql, qr, delta)
        self.val[node] = max(self.val[node * 2], self.val[node * 2 + 1])

    # ---------- public ----------
    def range_add(self, l, r, delta):
        if l <= r:                            # ignore empty ranges
            self._upd(1, 1, self.N, l, r, delta)

    def max_value(self):
        self._push(1, 1, self.N)              # root may still be lazy
        return self.val[1]


# ------------------------------------------------------------
# Main solution
# ------------------------------------------------------------
class Solution:
    # -------- static sieve (shared by all Solution objects) --
    _MAX_A       = 100_000
    _sieve_ready = False
    _is_prime    = [False] * (_MAX_A + 1)

    @classmethod
    def _build_sieve(cls):
        if cls._sieve_ready:
            return
        cls._is_prime[2:] = [True] * (cls._MAX_A - 1)
        limit = int(cls._MAX_A ** 0.5)
        for p in range(2, limit + 1):
            if cls._is_prime[p]:
                cls._is_prime[p * p :: p] = [False] * ((cls._MAX_A - p * p) // p + 1)
        cls._sieve_ready = True
    # --------------------------------------------------------

    def maximumCount(self, nums, queries):
        n = len(nums)
        if n == 1:                            # impossible to split into 2 non-empty parts
            return [0] * len(queries)

        Solution._build_sieve()
        is_prime = Solution._is_prime

        # ---------- per-prime state ----------
        cnt       = defaultdict(int)          # prime -> occurrences
        min_heap  = defaultdict(list)         # prime -> min-index heap
        max_heap  = defaultdict(list)         # prime -> max-index heap (store -idx)
        first_idx = {}                        # prime -> first index (if ≥2)
        last_idx  = {}                        # prime -> last  index
        distinct  = 0                         # # distinct primes in array

        seg = SegmentTree(n - 1)              # split positions k = 1 … n-1

        # ---------- helper functions ----------
        def clean_heaps(p):
            # drop stale indices (values changed by updates)
            while min_heap[p] and nums[min_heap[p][0]] != p:
                heapq.heappop(min_heap[p])
            while max_heap[p] and nums[-max_heap[p][0]] != p:
                heapq.heappop(max_heap[p])

        def interval_update(p, delta):
            # add/remove prime-interval [first+1, last] from seg tree
            if p in first_idx:                # only when prime appears ≥2 times
                seg.range_add(first_idx[p] + 1, last_idx[p], delta)

        def add_occ(p, idx):
            nonlocal distinct
            interval_update(p, -1)            # discard old interval (if any)

            cnt[p] += 1
            if cnt[p] == 1:
                distinct += 1
            heapq.heappush(min_heap[p], idx)
            heapq.heappush(max_heap[p], -idx)

            if cnt[p] >= 2:                   # create new (or larger) interval
                clean_heaps(p)
                first_idx[p] = min_heap[p][0]
                last_idx[p]  = -max_heap[p][0]
                interval_update(p, 1)

        def del_occ(p, idx):
            nonlocal distinct
            interval_update(p, -1)            # remove current interval

            cnt[p] -= 1
            if cnt[p] == 0:
                distinct -= 1
                first_idx.pop(p, None)
                last_idx.pop(p, None)
            elif cnt[p] >= 2:
                clean_heaps(p)
                first_idx[p] = min_heap[p][0]
                last_idx[p]  = -max_heap[p][0]
                interval_update(p, 1)
            else:                             # exactly one left
                first_idx.pop(p, None)
                last_idx.pop(p, None)

        # ---------- build initial state ----------
        for i, v in enumerate(nums):
            if is_prime[v]:
                add_occ(v, i)

        # ---------- process queries ----------
        answers = []
        for idx, val in queries:
            old = nums[idx]
            if old != val:                    # only act when value changes
                if is_prime[old]:
                    del_occ(old, idx)
                nums[idx] = val
                if is_prime[val]:
                    add_occ(val, idx)

            # best split score = (#distinct primes) + (max #primes on both sides)
            answers.append(distinct + seg.max_value())

        return answers
