class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left_index = 0
        right_index =  len(heights) - 1
        maximum_water = float('-inf')

        while left_index < right_index:
            left_height = heights[left_index]
            right_height = heights[right_index]
            
            container_height = min(left_height, right_height)
            container_volume = container_height * (right_index - left_index)

            maximum_water = max(container_volume, maximum_water)

            if left_height < right_height:
                left_index += 1
            else:
                right_index -= 1
        
        return maximum_water
