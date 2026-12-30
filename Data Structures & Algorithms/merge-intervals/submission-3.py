class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        merged_intervals = [intervals[0]]
        

        for index in range(1, len(intervals)):
            start_time, end_time = intervals[index]
            prev_end_time = merged_intervals[-1][1]

            if start_time <= prev_end_time:
                merged_intervals[-1][1] = max(prev_end_time, end_time)
            else:
                merged_intervals.append([start_time, end_time])
        
        return merged_intervals
