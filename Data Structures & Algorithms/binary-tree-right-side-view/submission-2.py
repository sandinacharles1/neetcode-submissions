# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''

'''
from collections import deque
class Solution:
    #O(n) space and O(n) time
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        output = []
        nodes = deque([root])
        
        def bfs():
            if not root:
                return 
            
            while nodes:
                node_per_level = len(nodes)
                
                for curr_node in range(node_per_level):
                    node = nodes.popleft()
                    
                    if node.right: 
                        nodes.append((node.right))
                    if node.left: 
                        nodes.append((node.left))

                    if curr_node == 0:
                        output.append(node.val)
        bfs()
        return output
