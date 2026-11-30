"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda meeting: meeting.start)
        end_time = 0
        for meeting in intervals:
            if meeting.start >= end_time: end_time = meeting.end
            else: return False
        return True