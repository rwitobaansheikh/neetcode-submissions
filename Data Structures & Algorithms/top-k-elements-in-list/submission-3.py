class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts={}
        freq=[ [] for i in range(len(nums)+1) ]

        for num in nums:
            counts[num]=1+counts.get(num,0)

        for n,c in counts.items():
            freq[c].append(n)
        
        res=[]

        i=len(freq)-1
        while i>0:
            for n in freq[i]:
                res.append(n)
                if len(res)==k:
                    return res
            
            i-=1
        
        pass

        