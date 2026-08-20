class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(-101)
        tail = dummy

        L1_ptr = list1
        L2_ptr = list2

        while L1_ptr and L2_ptr:
            if L1_ptr.val <= L2_ptr.val:
                tail.next = L1_ptr
                L1_ptr = L1_ptr.next
            else:
                tail.next = L2_ptr
                L2_ptr = L2_ptr.next
            tail = tail.next

        # Attach the rest of the non-empty list
        if L1_ptr:
            tail.next = L1_ptr
        if L2_ptr:
            tail.next = L2_ptr

        return dummy.next
