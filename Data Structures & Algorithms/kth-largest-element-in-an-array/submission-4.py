class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        #min-heap: pops the smallest number and keeps a list size k of the remaining largest
        k_largest_elements = nums[:k]
        heapq.heapify(k_largest_elements)
        
        for i in range(k, len(nums)):
            heapq.heappushpop(k_largest_elements, nums[i])
        
        return k_largest_elements[0]