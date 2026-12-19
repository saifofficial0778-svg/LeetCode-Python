# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if root is None:
            return True

        q=deque()
        q.append((root.left,root.right))

        while q:
            node_left,node_right=q.popleft()
            
            if node_left is None and node_right is None:
                continue
            if node_left is None or node_right is None:
                return False
            if node_left.val!=node_right.val:
                return False
            q.append((node_left.left,node_right.right))
            q.append((node_left.right,node_right.left))
        return True
        