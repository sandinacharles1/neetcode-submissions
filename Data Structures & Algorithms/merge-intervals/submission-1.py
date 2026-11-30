class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda times: times[0])
        current_interval = intervals[0]
        output = []
        print(intervals)
        for interval in range(1, len(intervals)):
            time = intervals[interval]
            if time[0] > current_interval[1]:
                output.append(current_interval.copy())
                current_interval = time
            else:
                current_interval[1] = max(time[1], current_interval[1])
        output.append(current_interval)
        return output