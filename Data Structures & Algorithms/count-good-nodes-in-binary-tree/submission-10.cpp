/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    int goodcount =0;
    int dfs(TreeNode* tree, int maxs){
        if (tree == nullptr){
            return goodcount;
        }
        if (tree-> val >= maxs){
            goodcount++;
        }
        dfs(tree->right, max(tree->val, maxs));
        dfs(tree->left, max(tree->val, maxs));
        return goodcount;

    }
    int goodNodes(TreeNode* root) {
        return dfs(root, root->val);
        
    }
};
