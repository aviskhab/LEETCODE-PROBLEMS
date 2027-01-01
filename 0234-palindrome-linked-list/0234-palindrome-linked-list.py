from typing import Optional


class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return True

        def reverse(node: Optional[ListNode]) -> Optional[ListNode]:
            prev = None
            curr = node
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev

        # 1) Find end of first half
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # 2) Reverse second half in place
        second_head = reverse(slow.next)

        # 3) Compare halves (second half is length floor(n / 2))
        is_pal = True
        p1, p2 = head, second_head
        while p2:
            if p1.val != p2.val:
                is_pal = False
                break
            p1 = p1.next
            p2 = p2.next

        # 4) Restore original list structure before returning
        slow.next = reverse(second_head)
        return is_pal