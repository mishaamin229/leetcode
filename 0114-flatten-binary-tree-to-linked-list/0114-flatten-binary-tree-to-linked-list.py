# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:

        curr = root

        while curr:

            if curr.left:

                # Save the right subtree
                right_subtree = curr.right

                # Move left subtree to the right
                curr.right = curr.left
                curr.left = None

                # Find the rightmost node
                temp = curr.right

                while temp.right:
                    temp = temp.right

                # Attach the original right subtree
                temp.right = right_subtree

            # Move to the next node
            curr = curr.right
