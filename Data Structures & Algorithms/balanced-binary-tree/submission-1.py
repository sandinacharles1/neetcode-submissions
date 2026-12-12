# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''
To figure out if its balanced, we have to INDIVIDUALLY count node on LEFT & right. and the information we send up to the parent node will be both TRUE and that nodes' max height 

At an individual node: We RECEIVE info from child nodes (left, right). At the end we have no nodes (we return 0), at the one before that, we return 1 + child up to the next

Base case: if root = null (return 0)
Work: right, left = count the height
Return: abs(right - left) <= 1, 1 + max(right,left)  
Wait, we have to end off knowing that right AND left are true. returing
'''
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def Balanced(root):
            if not root:
                return [0, True]
            
            right = Balanced(root.right)
            right_height, right_bool = right[0], right[1]

            left = Balanced(root.left)
            left_height, left_bool = left[0], left[1]

            balanced_node = right_bool and left_bool and (abs(right_height - left_height) <= 1)
            
            return [1 + max(right_height, left_height), balanced_node]
        
        return Balanced(root)[1]