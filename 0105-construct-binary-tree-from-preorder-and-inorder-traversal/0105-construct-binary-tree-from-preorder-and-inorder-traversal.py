# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        inorder_map={}
        for i in range(len(inorder)):
            inorder_map[inorder[i]]=i
        preorder_idx=0
        def helper(left,right):
            nonlocal preorder_idx
            if left>right:
                return None
            root_val=preorder[preorder_idx]
            preorder_idx+=1
            root=TreeNode(root_val)
            mid=inorder_map[root_val]
            root.left=helper(left,mid-1)
            root.right=helper(mid+1,right)
            return root
        return helper(0,len(inorder)-1)
        