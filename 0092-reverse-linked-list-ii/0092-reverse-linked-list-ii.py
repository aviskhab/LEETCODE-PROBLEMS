
class Solution:
    def reverseBetween(self, head, left, right):
        dummy = ListNode(0)
        dummy.next = head

        # Move prev to the node just before left
        prev = dummy

        for _ in range(left - 1):
            prev = prev.next

        # Start of the sublist to reverse
        curr = prev.next

        # Reverse the sublist using head insertion
        for _ in range(right - left):
            temp = curr.next

            curr.next = temp.next
            temp.next = prev.next
            prev.next = temp

        return dummy.next
