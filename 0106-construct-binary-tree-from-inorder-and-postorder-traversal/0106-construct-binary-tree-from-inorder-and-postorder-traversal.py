class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:

        if not inorder or not postorder:
            return None

        root_val = postorder.pop()
        root = TreeNode(root_val)

        index = inorder.index(root_val)

        # Build right subtree first
        root.right = self.buildTree(inorder[index + 1:], postorder)

        # Build left subtree
        root.left = self.buildTree(inorder[:index], postorder)

        return root