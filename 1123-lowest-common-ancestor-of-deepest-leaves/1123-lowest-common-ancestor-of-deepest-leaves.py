# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def lcaDeepestLeaves(self, root: TreeNode | None) -> TreeNode | None:
        def solve(node):
            if node is None:
                return 0 ,None
            lh,left_lca =solve(node.left)
            rh,right_lca =solve(node.right)
            if lh==rh:
                return 1+lh,node
            if lh>rh:
                return 1+lh,left_lca
            if rh>lh:
                return 1+rh,right_lca
            
        return solve(root)[1]
            