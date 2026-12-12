# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        result=[]
        if root is None:
            return result

        d=deque()
        d.append(root)

        while d:
            size=len(d)
            level=[]

            for _ in range(size):
                e=d.popleft()
                level.append(e.val)
                if e.left is not None:
                    d.append(e.left)
                if e.right is not None:
                    d.append(e.right)

            result.append(level)
        return result
        