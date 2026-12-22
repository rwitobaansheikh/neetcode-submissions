class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups={}
        for s in strs:
            key=[0]*26
            for ch in s:
                key[ord(ch)-ord('a')]+=1
            key=tuple(key)
            if key not in groups.keys():
                groups[key]=[s]
            else:
                groups[key].append(s)

        return list(groups.values())



        