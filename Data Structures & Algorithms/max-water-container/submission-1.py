class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        Water = min(heights) * index
        
        We can start off big, with the the farthest spread at index0 & lastindex. then we make it smaller by moving our pointer up by whichever one has the smallest height. We start with opposite pointers (not nearby) so that we start off knowing it will onl get better because we maximized our width
        '''
        left_bar, right_bar = 0, len(heights) - 1
        most_water = float('-inf')

        while left_bar  < right_bar:
            left_height, right_height = heights[left_bar], heights[right_bar]
            
            water_contained = min(left_height, right_height) * (right_bar - left_bar)
            most_water = max(most_water, water_contained)
            
            if left_height < right_height:
                left_bar += 1
            elif left_height >= right_height: #it will always do the minimum height, so if theyre equal it doesnt matter
                right_bar -= 1
        return most_water