class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash={}
        for i,num in enumerate(nums):
            diff=target-num
            if num in hash.keys():
                return [hash[num],i]
            else:
                hash[diff]=i

        pass
        