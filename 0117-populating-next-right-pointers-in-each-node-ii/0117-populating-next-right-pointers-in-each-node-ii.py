
class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':

        if not root:
            return root

        leftmost = root

        while leftmost:

            dummy = Node(0)
            tail = dummy

            curr = leftmost

            while curr:

                if curr.left:
                    tail.next = curr.left
                    tail = tail.next

                if curr.right:
                    tail.next = curr.right
                    tail = tail.next

                curr = curr.next

            leftmost = dummy.next

        return root
