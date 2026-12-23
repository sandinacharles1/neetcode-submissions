from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        cells_to_visit = deque()
        visited_cells = set() #(row,col)
        
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        land, treasure = 2**31 - 1, 0
        
        max_row, max_col = len(grid), len(grid[0])

        def _propogate_distances():
            while cells_to_visit:
                row, col = cells_to_visit.popleft()
                for delta_row, delta_col in directions:
                    next_row = row + delta_row
                    next_col = col + delta_col
                    next_cell = (next_row, next_col)
                    if (
                        0 <= next_row < max_row
                        and 0 <= next_col < max_col
                        and grid[next_row][next_col] == land
                        and next_cell not in visited_cells
                    ):
                        grid[next_row][next_col] = grid[row][col] + 1
                        cells_to_visit.append(next_cell)
                        visited_cells.add(next_cell)
        
        for row_idx, row in enumerate(grid):
            for col_idx, value in enumerate(row):
                cell = (row_idx,col_idx)
                if value == treasure:
                    cells_to_visit.append(cell)
                    visited_cells.add(cell)
       
        _propogate_distances()
