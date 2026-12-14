class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefprod=[1]*len(nums)
        postprod=[1]*len(nums)
        for i in range(1,len(nums)):
            prefprod[i]=prefprod[i-1]*nums[i-1]
            postprod[len(nums)-1-i]=postprod[len(nums)-i]*nums[len(nums)-i]
        res=[]
        for i in range(len(nums)):
            res.append(prefprod[i]*postprod[i])
        return res


