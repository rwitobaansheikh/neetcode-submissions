class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map={}

        for s in strs:
            char_count_s=[0]*26
            for i in s:
                char_count_s[ord(i)-ord('a')]+=1
            char_count_s=tuple(char_count_s)
            if char_count_s in map.keys():
                map[char_count_s].append(s)
            else:
                map[char_count_s]=[s]

        return list(map.values())