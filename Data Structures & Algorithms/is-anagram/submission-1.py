class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 
        
        Count_s ={}
        Count_t ={}
        
        for i in range(len(s)):
            Count_s[s[i]] = Count_s.get(s[i],0) + 1
            Count_t[t[i]] = Count_t.get(t[i],0) + 1

        if Count_s != Count_t:
            return False

        return True