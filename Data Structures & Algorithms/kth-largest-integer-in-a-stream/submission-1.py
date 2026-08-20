import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.my_k = k
        self.my_heap = nums
        heapq.heapify(nums)

    def add(self, val: int) -> int:
        heapq.heappush(self.my_heap, val)
        res = heapq.nlargest(self.my_k, self.my_heap)
        return res[self.my_k-1]

        
