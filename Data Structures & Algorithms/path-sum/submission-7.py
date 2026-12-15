# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        def dfs(root, targetSum): 
            if not root: 
                return False

            targetSum -= root.val

            if targetSum  == 0 and not root.left and not root.right: 
                return True
            
            if dfs(root.left, targetSum): 
                return True
            
            elif dfs(root.right, targetSum): 
                return True

            return False

        return dfs(root, targetSum)