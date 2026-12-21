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
            q=deque()
            q.append((root,subRoot))
            while q:
                node_left,node_right=q.popleft()
                if node_left is None and node_right is None:
                    continue
                if node_left is None or node_right is None:
                    return False
                if node_left.val!=node_right.val:
                    return False
                q.append((node_left.left,node_right.left))
                q.append((node_left.right,node_right.right))
            return True
        return(
            isSameTree(root, subRoot) or
            self.isSubtree(root.left, subRoot) or
            self.isSubtree(root.right, subRoot)
        )
            
        