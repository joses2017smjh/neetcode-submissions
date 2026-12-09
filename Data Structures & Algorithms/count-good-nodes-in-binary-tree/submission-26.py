# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
            count = 0
            def dfs(root, maxv):
                res = 0
                if (root is None):
                    return 0
                if root.val >= maxv:
                    res = 1
                
                res += dfs(root.left, max(root.val, maxv))
                res += dfs(root.right, max(root.val, maxv))
                return res

            return dfs(root, root.val)
        