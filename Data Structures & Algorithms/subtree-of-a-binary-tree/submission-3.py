# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(root,subRoot):
            if not subRoot and not root:
                return True
            
            if not root or not subRoot or root.val != subRoot.val:
                return False
            
            return sameTree(root.right, subRoot.right) and sameTree(root.left,subRoot.left)
        
        def dfs(root,subRoot):
            if not subRoot:
                return True 
            if not root:
                return False
            
            if sameTree(root, subRoot):
                return True
            
            return dfs(root.right, subRoot) or dfs(root.left,subRoot) 
        
        return dfs(root, subRoot)
                
