class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.my_k = k
        self.my_nums = nums
        
    def add(self, val: int) -> int:
        self.my_nums.append(val)
        self.my_nums.sort(reverse = True)
        return self.my_nums[self.my_k-1]
