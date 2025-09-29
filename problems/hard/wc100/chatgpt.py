import heapq

class Solution(object):
    def minimumPairRemoval(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 1:
            return 0

        # Nodes linked by prev and next
        class Node:
            def __init__(self, val, index):
                self.val = val
                self.prev = None
                self.next = None
                self.index = index  # to break ties in heap
                self.alive = True   # used for validation

        # Initial linked list
        nodes = [Node(val, i) for i, val in enumerate(nums)]
        for i in range(n):
            if i > 0:
                nodes[i].prev = nodes[i - 1]
            if i < n - 1:
                nodes[i].next = nodes[i + 1]

        head = nodes[0]

        # Min heap of (sum, index, left_node)
        heap = []
        for i in range(n - 1):
            heapq.heappush(heap, (nodes[i].val + nodes[i + 1].val, i, nodes[i]))

        ops = 0

        def is_non_decreasing_from(head):
            curr = head
            while curr and curr.next:
                if curr.val > curr.next.val:
                    return False
                curr = curr.next
            return True

        while not is_non_decreasing_from(head):
            # Pop until valid
            while heap:
                total, idx, node = heapq.heappop(heap)
                right = node.next
                if not node.alive or not right or not right.alive:
                    continue
                break
            else:
                break  # heap exhausted

            # Merge node and right
            merged_val = node.val + right.val
            new_node = Node(merged_val, node.index)
            left = node.prev
            rnext = right.next

            if left:
                left.next = new_node
                new_node.prev = left
            else:
                head = new_node

            if rnext:
                rnext.prev = new_node
                new_node.next = rnext

            node.alive = False
            right.alive = False

            # Insert new pairs into heap
            if new_node.prev and new_node.prev.alive:
                heapq.heappush(heap, (new_node.prev.val + new_node.val, new_node.prev.index, new_node.prev))
            if new_node.next and new_node.next.alive:
                heapq.heappush(heap, (new_node.val + new_node.next.val, new_node.index, new_node))

            ops += 1

        return ops
