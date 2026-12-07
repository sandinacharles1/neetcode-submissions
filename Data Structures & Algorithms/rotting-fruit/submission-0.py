class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rotten, to_rot = set(), deque()
        max_row, max_col = len(grid), len(grid[0])
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        fresh_oranges = 0
        
        for row_index, row in enumerate(grid):
            for col_index, value in enumerate(row):
                position = (row_index,col_index)
                if value == 2: 
                    rotten.add(position)
                    to_rot.append(position)
                elif value == 1:
                    fresh_oranges += 1

        def rot(row, col): 
            nonlocal fresh_oranges
            for direction in directions:
                vertical, horizantal = direction
                next_row = row + vertical
                next_col = col + horizantal
                position = (next_row, next_col)
                if (
                    0 <= next_row < max_row
                    and 0 <= next_col < max_col
                    and position not in rotten
                    and grid[next_row][next_col] == 1
                    ):
                    rotten.add(position)
                    to_rot.append(position)
                    fresh_oranges -= 1
        
        minutes = 0
        while to_rot:
            rotten_this_min = len(to_rot)
            for _ in range(rotten_this_min):
                rotten_row, rotten_col = to_rot.popleft()
                rot(rotten_row, rotten_col)
            if to_rot: minutes += 1
        
        return minutes if fresh_oranges == 0 else -1