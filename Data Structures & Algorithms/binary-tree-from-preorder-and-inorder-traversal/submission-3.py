class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        mp = {val: i for i, val in enumerate(inorder)}
        pre_idx = 0

        def dfs(l, r):
            nonlocal pre_idx

            if l > r:
                return None

            # Create the root
            root = TreeNode(preorder[pre_idx])
            pre_idx += 1

            # Find the root's index in inorder
            mid = mp[root.val]

            # Construct the left subtree
            root.left = dfs(l, mid - 1)

            # Construct the right subtree
            root.right = dfs(mid + 1, r)

            return root

        return dfs(0, len(inorder) - 1)