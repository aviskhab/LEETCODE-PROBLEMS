from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:

  def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
    if not head or not head.next:
      return head

    # 1. Calculate total length of the list
    n = 0
    curr = head
    while curr:
      n += 1
      curr = curr.next

    dummy = ListNode(0, head)
    step = 1

    # 2. Bottom-up merge sublists of size 1, 2, 4, 8, ...
    while step < n:
      tail = dummy
      curr = dummy.next

      while curr:
        left = curr
        right = self._split(left, step)
        curr = self._split(right, step)
        tail = self._merge(left, right, tail)

      step *= 2

    return dummy.next

  def _split(
      self, head: Optional[ListNode], size: int
  ) -> Optional[ListNode]:
    """Detaches the first `size` nodes and returns the head of the remainder."""
    for _ in range(size - 1):
      if not head:
        break
      head = head.next

    if not head:
      return None

    remainder = head.next
    head.next = None
    return remainder

  def _merge(
      self, l1: Optional[ListNode], l2: Optional[ListNode], tail: ListNode
  ) -> ListNode:
    """Merges two sorted lists onto `tail` and returns the new tail."""
    curr = tail
    while l1 and l2:
      if l1.val <= l2.val:
        curr.next = l1
        l1 = l1.next
      else:
        curr.next = l2
        l2 = l2.next
      curr = curr.next

    curr.next = l1 if l1 else l2
    while curr.next:
      curr = curr.next

    return curr