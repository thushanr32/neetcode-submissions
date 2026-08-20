# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        sum_t1 = 0
        l1_curr = l1
        i = 0

        while l1_curr:
            sum_t1 += l1_curr.val * (10**i)
            i += 1
            l1_curr = l1_curr.next

        sum_t2 = 0
        l2_curr = l2
        j = 0

        while l2_curr:
            sum_t2 += l2_curr.val * (10**j)
            j += 1
            l2_curr = l2_curr.next

        sum_t = sum_t1 + sum_t2

        print(sum_t)

        iter_nums = [int(d) for d in str(sum_t)]

        iter_nums = iter_nums[::-1]

        print(iter_nums)
        
        ret_node = ListNode(iter_nums[0])
        curr = ret_node
        i = 1

        while i < len(iter_nums):
            curr.next = ListNode(iter_nums[i])
            curr = curr.next
            i += 1

        return ret_node
        



        



        