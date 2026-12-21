# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(s) != len(t):
#             return False
#         sortedS = sorted(s)
#         sortedT = sorted(t)
#         if sortedS == sortedT:
#             return True
#         else: 
#             return False
        
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        alphMap = [0]*26
        for i in range(len(s)):
            alphMap[ord(s[i]) - ord('a')] += 1
            alphMap[ord(t[i]) - ord('a')] -= 1
        for values in alphMap:
            if values != 0:
                return False
        return True
