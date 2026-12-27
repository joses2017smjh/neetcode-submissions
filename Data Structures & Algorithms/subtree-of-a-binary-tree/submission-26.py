# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root: return False
        if not subRoot: return True

        if self.dfs(root, subRoot):
            return True
        return (self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot))

    def dfs(self, cur, sec):
        if not sec and not cur:
            return True
        if sec and cur and sec.val == cur.val:
            return (self.dfs(cur.left, sec.left) and self.dfs(cur.right, sec.right))
        return False

