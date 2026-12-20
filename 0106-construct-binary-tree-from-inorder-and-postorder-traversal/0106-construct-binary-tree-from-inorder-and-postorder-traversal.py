# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        inorder_map={}
        for i in range(len(inorder)):
            inorder_map[inorder[i]]=i
        postorder_idx=len(postorder)-1
        def helper(left,right):
            nonlocal postorder_idx
            if left>right:
                return None
            root_val=postorder[postorder_idx]
            postorder_idx-=1
            root=TreeNode(root_val)
            mid=inorder_map[root_val]
            root.right=helper(mid+1,right)
            root.left=helper(left,mid-1)
            return root
        return helper(0,len(inorder)-1)
        