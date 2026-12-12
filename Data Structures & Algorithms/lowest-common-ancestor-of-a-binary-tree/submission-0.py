# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
'''
Option 1: Set of ancestor node for . Check if the ancestor is in both and return ancestors value. This doesn't work because the set doesn't track position. Unless we initalize the set while backtracking (from recursion) and so the first common node will be inherently the lowest /closest. However, wee can only evaluate one root at once. So maybe we could find a single node, initialize the set, and we do it for the other one but that time we check if the ancestors of that is in the set

1. initalize Set
2. We find p or q
3. We mark its ancestors
4. We find the other
5. we check its past ancestors 
'''
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        ancestors = set()
        LCA = None
        
        def findNodes(root):
            if root == p:
                ancestors.add(root)
                return True
            
            if not root:
                return False

            left_search = findNodes(root.left)
            right_search = findNodes(root.right)
            
            if left_search or right_search: 
                ancestors.add(root)
                return True
            
            return False

        def compareNodes(root):
            nonlocal LCA

            if root == q:
                if root in ancestors:
                   LCA = root
                return True
            
            if not root:
                return False

            left_search = compareNodes(root.left)
            right_search = compareNodes(root.right)
            
            if left_search or right_search: 
                if root in ancestors and not LCA:
                   LCA = root
                return True
            
            return False
        
        findNodes(root)
        compareNodes(root)
        return LCA