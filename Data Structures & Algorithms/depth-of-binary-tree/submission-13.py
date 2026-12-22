# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def dfs(tree):
            height = 0
            if tree is None:
                return 0;
            h1 = dfs(tree.left) + 1
            h2 = dfs(tree.right) + 1
            hieght= max(h1, h2)
            return hieght

        return dfs(root)