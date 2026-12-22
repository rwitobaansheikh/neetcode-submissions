class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_count={}
        for num in nums:
            if num in hash_count.keys():
                return True
            else:
                hash_count[num]=1
        return False
        