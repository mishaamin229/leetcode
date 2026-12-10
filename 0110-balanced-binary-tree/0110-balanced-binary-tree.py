# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def height(node):
            if node is None:
                return 0
            left=height(node.left)
            right=height(node.right)
            return 1+max(left,right)
        if root is None:
            return True
        left=height(root.left)
        right=height(root.right)
        return (abs(right-left)<=1 and self.isBalanced(root.left) and self.isBalanced(root.right))
        

        