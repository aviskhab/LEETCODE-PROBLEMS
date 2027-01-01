class Solution:
    def lowestCommonAncestor(
        self, root: "TreeNode", p: "TreeNode", q: "TreeNode"
    ) -> "TreeNode":
        lo, hi = (p.val, q.val) if p.val < q.val else (q.val, p.val)
        curr = root

        while curr:
            if hi < curr.val:
                curr = curr.left
            elif lo > curr.val:
                curr = curr.right
            else:
                return curr

        return curr