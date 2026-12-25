import sys
sys.setrecursionlimit(200000)

class Solution:
    def getDirections(self, root: Optional[TreeNode], startValue: int, destValue: int) -> str:
        def FindLCA(root):
            if not root:
                return
            if root.val in (startValue, destValue):
                return root
            
            left = FindLCA(root.left)
            right = FindLCA(root.right)

            if left and right:
                return root
            
            return left or right
        start_to_lca = []
        lca_to_end = []
        directions = []
        def find_path(node):
            nonlocal start_to_lca, lca_to_end, directions
            if not node:
                return
            if node.val == startValue:
                for direction in directions:
                    if direction in ("L", "R"):
                        start_to_lca.append("U")
            
            if node.val == destValue:
                lca_to_end = [direction for direction in directions]
            
            directions.append("L")
            find_path(node.left)
            directions.pop()

            directions.append("R")
            find_path(node.right)
            directions.pop()

            return

        find_path(FindLCA(root))
        return "".join(start_to_lca + lca_to_end)
