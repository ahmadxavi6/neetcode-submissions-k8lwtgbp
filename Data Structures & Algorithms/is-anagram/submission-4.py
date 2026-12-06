class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        res = {}
        for n , i in zip(s,t):
            res[n] = res.get(n,0) + 1
            res[i] = res.get(i,0) - 1 
        for s in res.values() :
            if s != 0:
                return False
        return True
        