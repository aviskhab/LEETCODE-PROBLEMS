from typing import List, Optional

class Solution:
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:

        def generate(start, end):
            if start > end:
                return [None]

            result = []

            for i in range(start, end + 1):
                leftTrees = generate(start, i - 1)
                rightTrees = generate(i + 1, end)

                for left in leftTrees:
                    for right in rightTrees:
                        root = TreeNode(i)
                        root.left = left
                        root.right = right
                        result.append(root)

            return result

        if n == 0:
            return []

        return generate(1, n)