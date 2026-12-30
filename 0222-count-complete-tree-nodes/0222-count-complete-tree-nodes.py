from typing import Optional


class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        def left_height(node: Optional[TreeNode]) -> int:
            h = 0
            while node:
                h += 1
                node = node.left
            return h

        total = 0
        curr = root
        left_h = left_height(root.left)

        while curr:
            right_h = left_height(curr.right)
            if left_h == right_h:
                # Left subtree is perfect of height left_h: 1 + (2^left_h - 1)
                total += 1 << left_h
                curr = curr.right
                left_h = right_h - 1
            else:
                # Right subtree is perfect of height right_h: 1 + (2^right_h - 1)
                total += 1 << right_h
                curr = curr.left
                left_h -= 1

        return total