from collections import defaultdict
from itertools import combinations

class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        #Sort all information
        visit_info = sorted(zip(username,timestamp,website))
        visit_info.sort()

        #Key by user
        user_visits = defaultdict(list)
        for (user,time,site) in visit_info:
            user_visits[user].append(site)

        #Get patterns
        pattern_frequencies = defaultdict(int)
        for user, sites in user_visits.items():
            for pattern in set(combinations(sites,3)): #INDIVIDUAL patterns for each person. set
                pattern_frequencies[pattern] += 1
        
        #Acquire maximum
        best_pattern = None
        max_freq = 0

        for pattern, frequency, in pattern_frequencies.items():
            if frequency > max_freq:
                max_freq = frequency
                best_pattern = pattern
            elif frequency == max_freq:
                best_pattern = min(best_pattern, pattern)
        return list(best_pattern)        
