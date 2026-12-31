# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        low = float('-inf')
        high = float('inf')
    
        def valid(node, low, high):
            if not node:
                return True
            if low < node.val < high:
                left = valid(node.left, low, node.val)
                right = valid(node.right, node.val, high)

                return (left and right)
            else:
                return False
        
        return valid(root, low, high)
        