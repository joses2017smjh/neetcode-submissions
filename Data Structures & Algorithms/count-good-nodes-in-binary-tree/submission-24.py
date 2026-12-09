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
                nonlocal count
                if (root is None):
                    return count
                if root.val >= maxv:
                    count +=1
                
                dfs(root.left, max(root.val, maxv))
                dfs(root.right, max(root.val, maxv))
                #return count

            dfs(root, root.val)
            return count
        