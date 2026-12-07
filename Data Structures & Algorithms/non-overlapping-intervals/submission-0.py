class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: (x[1],x[0]))
        
        current_end = float('-inf')
        intervals_to_remove = 0
        
        for interval in intervals:
            start, end = interval
           
            if start >= current_end:
                current_end = end
                continue

            if start < current_end:
                intervals_to_remove += 1

        return intervals_to_remove
        '(1) We sort by end-times BECAUSE if two items overlap, we want to reduce the likelihood of right-side collision by choosing the earlier end time. Thus, we only need to store end times becasuse since we ascend end times it will always be in asceneding order (2) When looping through, we keep track of the shortest (beginning) end time. If we come across an overlap with a further end time, we remove it. Otherwise, we edit the end time. (HOW) By using this greedy algorithm, we reduce collisions by removing the furthest one when comparing two. Thus reducing possible overlap. Specifically, this minimizes by removing the furthest interval, which could accidentally take up more space. So when looking at overlapping intervals we have two choices on what to remove, and it should be the one that has most potential to cause issues by spanning more space.'