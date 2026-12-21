# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        result=[]
        if root is None:
            return result
        q=deque()
        q.append(root)
        left_to_right=True

        while q:
            size=len(q)
            level=[]

            for _ in range(size):
                node=q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                
            if not left_to_right:
                level.reverse()
            result.append(level)
            left_to_right=not left_to_right
        return result
        
        