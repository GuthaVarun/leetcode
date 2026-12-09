class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd = {}
        td={}
        for i in s:
            sd[i]=sd.get(i,0)+1
        for j in t:
            td[j]=td.get(j,0)+1
        if sd==td:
            return True
        else:
            return False