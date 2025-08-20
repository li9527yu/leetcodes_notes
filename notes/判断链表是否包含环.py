class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        fast=head
        slow=head
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                ptr=head
                while ptr!=slow:
                    ptr=ptr.next
                    slow=slow.next
                return ptr
        
        return None