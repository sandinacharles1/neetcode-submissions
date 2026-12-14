# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        order = []
        if not root:
            return order

        nodes = deque([root])

        while nodes:
            nodes_per_level = len(nodes)
            
            for node in range(len(nodes)):
                curr_node = nodes.popleft()
                
                if curr_node.left: nodes.append(curr_node.left)
                if curr_node.right: nodes.append(curr_node.right)

                if node == 0:
                    order.append([curr_node.val])
                else:
                    order[-1].append(curr_node.val)
        return order