# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        LCA = None
        
        def findNodes(root):
            if not root: 
                return None
            
            if root in (p,q): 
                return root
            
            #With two numbers, they can separate left or right. So search left and right
            left_search = findNodes(root.left)
            right_search = findNodes(root.right)
            
            #At a given moment in backtracking, if both right & left returned a root, then that implies we are at the LCA. We keep returning (since we can't break the stack)
            if left_search and right_search: 
                return root #Find acestor root where they both separate
            #Our main return will return whatever root value it found. This is important. Withh right_search and left_search, when we return root, that NEW (not original) root gets returned upwards as the ancestor on whatever side. until we reachh the first node, we just keep returning whichever hodls the value
            return right_search or left_search
        
        return findNodes(root)