# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if subRoot is None:
            return True

        if root is None:
            return False

        def isSameTree(root,subRoot):
            d=deque()
            d.append((root,subRoot))

            while d:
                tree_left,tree_right=d.popleft()
                if tree_left is None and tree_right is None:
                    continue
                if tree_left is None or tree_right is None:
                    return False
                if tree_left.val!=tree_right.val:
                    return False
                d.append((tree_left.left,tree_right.left))
                d.append((tree_left.right,tree_right.right))

            return True

        return (
            isSameTree(root, subRoot) or
            self.isSubtree(root.left, subRoot) or
            self.isSubtree(root.right, subRoot)
        )

            