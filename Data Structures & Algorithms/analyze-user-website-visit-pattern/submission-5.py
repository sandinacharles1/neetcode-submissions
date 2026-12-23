from collections import defaultdict
from itertools import combinations
class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        visit_info = sorted(zip(username,timestamp,website))

        user_visits = defaultdict(list)
        for (user,time,site) in visit_info:
            user_visits[user].append(site)
        
        pattern_freqs = defaultdict(int)
        for user, site in user_visits.items():
            for pattern in set(combinations(site,3)):
                pattern_freqs[pattern] += 1
        
        best_pattern = None
        best_frequency = 0
        for pattern, freq in pattern_freqs.items():
            if freq > best_frequency or (freq == best_frequency and pattern < best_pattern):
                best_pattern = pattern
                best_frequency = freq
        
        return list(best_pattern)