class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        max_row = len(grid)
        max_col = len(grid[0])
        visited =  set()
        to_visit = deque()
        
        #Find ONE island. 
        def searchIsland():
            while to_visit:
                row, col = to_visit.popleft()
                directions = [(0,1),(0,-1),(1,0),(-1,0)] #(row,col)
                
                for vertical, horizantal in directions:
                    row += vertical
                    col += horizantal
                    grid_position = (row,col)

                    if (
                        0 <= row < max_row
                        and 0 <= col < max_col
                        and grid_position not in visited
                        and grid[row][col] == "1"
                        ):

                        visited.add(grid_position)
                        to_visit.append(grid_position)
                    
                    row -= vertical
                    col -= horizantal
        
        island_count = 0
        for row_idx, row in enumerate(grid):
            for col_idx, value in enumerate(row):
                grid_position = (row_idx,col_idx)
                if value == "1" and grid_position not in visited:
                    visited.add(grid_position)
                    to_visit.append(grid_position)
                    island_count += 1
                    searchIsland()
        
        return island_count