class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode(0)
        dummy.next = head

        prev = dummy
        curr = head

        while curr:
            # Check if current value is duplicated
            if curr.next and curr.val == curr.next.val:

                # Skip all nodes having the same value
                while curr.next and curr.val == curr.next.val:
                    curr = curr.next

                # Remove all occurrences
                prev.next = curr.next

            else:
                prev = prev.next

            curr = curr.next

        return dummy.next 