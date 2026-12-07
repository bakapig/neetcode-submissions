class Solution:
    def isValidBST(
        self,
        root: Optional[TreeNode],
        low: float = float("-inf"),
        high: float = float("inf"),
    ) -> bool:
        if root is None:
            return True

        if root.left is not None:
            if root.left.val <= low or root.left.val >= root.val:
                return False

        if root.right is not None:
            if root.right.val <= root.val or root.right.val >= high:
                return False

        return (
            self.isValidBST(root.left, low, root.val)
            and self.isValidBST(root.right, root.val, high)
        )