class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        prev_end_time = intervals[0][1]
        merged_intervals = [intervals[0]]
        

        for index in range(1, len(intervals)):
            start_time, end_time = intervals[index]

            if start_time <= prev_end_time:
                prev_end_time = max(prev_end_time, end_time)
                merged_intervals[-1][1] = prev_end_time
            else:
                prev_end_time = end_time
                merged_intervals.append([start_time, end_time])
        
        return merged_intervals
