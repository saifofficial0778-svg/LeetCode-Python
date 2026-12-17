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
            node_l,node_r=d.popleft()
            if node_l is None and node_r is None:
                continue

            if node_l is None or node_r is None:
                return False

            if node_l.val != node_r.val:
                return False
            d.append((node_l.left,node_r.left))
            d.append((node_l.right,node_r.right))
        return True