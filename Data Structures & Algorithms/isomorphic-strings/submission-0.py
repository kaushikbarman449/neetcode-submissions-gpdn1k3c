class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        S = len(s)
        T = len(t)
        if S != T:
            return False

        mapping = {}        # S --> T
        sett = set()        # Tracks T

        for i in range(S):
            if s[i] not in mapping:
                if t[i] in sett:
                    return False
                else:
                    mapping[s[i]] = t[i]
                    sett.add(t[i])
            elif mapping[s[i]] != t[i]:
                return False
        
        return True