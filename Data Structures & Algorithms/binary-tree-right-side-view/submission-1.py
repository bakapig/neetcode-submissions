# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        result = []
        def dfs(node: Optional[TreeNode], depth: int):
            if not node:
                return

            # First time reaching this depth means this is the rightmost node
            if depth == len(result):
                result.append(node.val)

            # Prioritize right child first
            dfs(node.right, depth+1)
            dfs(node.left, depth+1)

        dfs(root, 0)
        return result

        
        