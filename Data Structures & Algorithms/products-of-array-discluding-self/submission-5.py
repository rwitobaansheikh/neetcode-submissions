class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=1
        out=[1]*len(nums)

        for i,num in enumerate(nums):
            out[i]=prefix
            prefix*=num

        postfix=1
        for i in range(len(nums)-1,-1,-1):
            out[i]*=postfix
            postfix*=nums[i]

        return out


        