# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        d=deque()
        d.append((p,q))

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
        