# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flipEquiv(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        # Both trees are empty
        if root1 is None and root2 is None:
            return True

        # Only one tree is empty
        if root1 is None or root2 is None:
            return False

        # Values are different
        if root1.val != root2.val:
            return False

        # Option 1: Without flipping
        no_flip = (
            self.flipEquiv(root1.left, root2.left) and
            self.flipEquiv(root1.right, root2.right)
        )

        # Option 2: With flipping
        flip = (
            self.flipEquiv(root1.left, root2.right) and
            self.flipEquiv(root1.right, root2.left)
        )

        return no_flip or flip