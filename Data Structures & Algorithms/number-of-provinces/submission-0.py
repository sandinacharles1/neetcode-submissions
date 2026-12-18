from collections import deque, defaultdict

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        result = 0
        visited = set()
        row_count = len(isConnected)
        
        def dfs(row):
            visited.add(row)
            
            for col, value in enumerate(isConnected[row]):
                if col not in visited and value == 1:
                    dfs(col) #but aren't we doing it by columns? is it meaning connected rows?

        for row in range(len(isConnected)):
            if row not in visited:
                dfs(row)
                result += 1
        
        return result




        