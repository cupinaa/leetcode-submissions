/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left),
 * right(right) {}
 * };
 */
class Solution {
public:
    TreeNode* sortedArrayToBST(vector<int>& nums) {
        return createTree(nums, 0, nums.size() - 1);
    }

private:
    TreeNode* createTree(vector<int>& nums, int first, int last) {
        if (first > last) {
            return nullptr;
        }
        int middle = (first + last) / 2;
        TreeNode* root = new TreeNode(nums[middle]);
        root->left = createTree(nums, first, middle - 1);
        root->right = createTree(nums, middle + 1, last);
        return root;
    }
};
