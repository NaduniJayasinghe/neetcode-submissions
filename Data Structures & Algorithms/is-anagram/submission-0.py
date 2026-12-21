class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        slen = len(s)
        tlen = len(t)
        if slen != tlen:
            return False
        sortedS = sorted(s)
        sortedT = sorted(t)
        if sortedS == sortedT:
            return True
        else: 
            return False
        