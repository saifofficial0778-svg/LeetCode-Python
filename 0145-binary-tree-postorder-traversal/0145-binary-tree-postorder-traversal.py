# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        result=[]

        def solve(node):
            if node is None:
                return result
            
            solve(node.left)
            solve(node.right)
            result.append(node.val)
        solve(root)
        return result
            
        