class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashedset=set(nums)
        res=0
        for num in nums:
            if num-1 not in hashedset:
                count=1
                while num+1 in hashedset:
                    count+=1
                    num=num+1
                res=max(res,count)
        return res
                
        