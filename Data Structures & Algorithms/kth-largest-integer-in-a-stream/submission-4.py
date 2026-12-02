import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = nums
        self.max_heap = []
        heapq.heapify(self.max_heap)
        self.k = k
        
        for num in nums:
            heapq.heappush(self.max_heap,num)
            if len(self.max_heap) > self.k:
                heapq.heappop(self.max_heap)
    
    def add(self, val: int) -> int:
        heapq.heappush(self.max_heap, val)
        if len(self.max_heap) > self.k: heapq.heappop(self.max_heap)
        return self.max_heap[0]

