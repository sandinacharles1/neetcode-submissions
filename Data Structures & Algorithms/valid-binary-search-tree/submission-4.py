# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''
We have to check at ANY given node, 

IF MOVING RIGHT: It's GREATER THAN parent node
IF MOVING LEFT: It's LESS than parent node


So any given node is essentially forced by these constraints, so we only need to remember two numbers since the range will only get tighter if its valid. 


'''
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validate(root, minimum, maximum):
            if not root:
                return True

            if not (minimum < root.val < maximum):
                return False
            
            right = validate(root.right, root.val, maximum)
            left  = validate(root.left, minimum, root.val)

            return right and left
        
        return validate(root, float('-inf'), float('inf'))