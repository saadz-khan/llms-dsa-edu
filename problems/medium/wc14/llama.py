class Solution(object):
    def findMaxSum(self, nums1, nums2, k):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :type k: int
        :rtype: List[int]
        """
        n = len(nums1)
        pairs = sorted(zip(nums1, nums2))
        max_sum = {}
        max_heap = []


        def heapify_up(heap, index):
            parent = (index - 1) // 2
            if parent < 0:
                return
            if heap[parent] < heap[index]:
                heap[parent], heap[index] = heap[index], heap[parent]
                heapify_up(heap, parent)


        def heapify_down(heap, index):
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index
            if left < len(heap) and heap[left] > heap[largest]:
                largest = left
            if right < len(heap) and heap[right] > heap[largest]:
                largest = right
            if largest != index:
                heap[largest], heap[index] = heap[index], heap[largest]
                heapify_down(heap, largest)


        for i, (num1, num2) in enumerate(pairs):
            max_heap.append(num2)
            heapify_up(max_heap, len(max_heap) - 1)
            if len(max_heap) > k:
                max_heap[0] = max_heap[-1]
                max_heap.pop()
                heapify_down(max_heap, 0)
            if i >= 1:
                max_sum[pairs[i-1][0]] = sum(max_heap)


        max_sum[pairs[-1][0]] = sum(max_heap)
        result = [0] * n
        for i, num in enumerate(nums1):
            result[i] = max_sum.get(num, 0)
        return result