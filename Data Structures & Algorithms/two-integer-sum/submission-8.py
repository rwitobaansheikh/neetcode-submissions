class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash={}
        for i,j in enumerate(nums):
            diff=target-j
            if diff in hash.keys():
                return [hash[diff],i]
            else:
                hash[j]=i

        pass
        