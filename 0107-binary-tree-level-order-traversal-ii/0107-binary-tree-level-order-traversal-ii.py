from collections import deque

class Solution:
    def levelOrderBottom(self, root):
        if not root:
            return []

        q = deque([root])
        result = []

        while q:
            level = []

            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            result.append(level)

        return result[::-1]