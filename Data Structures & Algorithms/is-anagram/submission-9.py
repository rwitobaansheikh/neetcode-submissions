class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_count_s={}
        hash_count_t={}
        for ch in s:
           hash_count_s[ch]= 1+hash_count_s.get(ch,0)
        
        for ch in t:
           hash_count_t[ch]= 1+hash_count_t.get(ch,0)

        return hash_count_s==hash_count_t