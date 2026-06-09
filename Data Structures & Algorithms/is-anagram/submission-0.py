from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_seen = defaultdict(lambda: 0)
        for l1 in s:
            s_seen[l1] = s_seen[l1] + 1 

        for l2 in t:
            s_seen[l2] = s_seen[l2] - 1
        
        for l, ct in s_seen.items():
            if ct != 0:
                return False
        
        return True
        
