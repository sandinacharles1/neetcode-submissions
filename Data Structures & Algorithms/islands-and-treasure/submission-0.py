class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        '''From each treasure chest, multi-search BFS (since the closest treasure chest will naturally reach to the closest land first. And then we only look at land thats unclaiimed (equals inf))'''
        to_explore = deque()
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        max_row, max_col = len(grid), len(grid[0])
        land_cell = 2**31 - 1
    
        def explore():
            row, col = to_explore.popleft()
            distance = grid[row][col]
            
            for direction in directions:
                vertical, horizantal = direction
                next_row, next_col = row + vertical, col + horizantal
                position = (next_row, next_col)

                if (
                    0 <= next_row < max_row
                    and 0 <= next_col < max_col
                    and grid[next_row][next_col] == land_cell
                    ):
                    grid[next_row][next_col] = distance + 1
                    to_explore.append(position)
        
        for row_index, row in enumerate(grid):
            for col_index, value in enumerate(row):
                if value == 0: to_explore.append((row_index,col_index))
        
        while to_explore: explore()
        