class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        def mergesort(nums,s,e):
            if e-s+1<=1:
                return nums
            m=(e+s)//2
            mergesort(nums,s,m)
            mergesort(nums,m+1,e)
            merge(nums,s,m,e)
            return nums
        def merge(nums,s,m,e):
            
            i,j=0,0
            k=s
            L=nums[s:m+1]
            R=nums[m+1:e+1]
            while i<len(L) and j<len(R):
                if L[i]<=R[j]:
                    nums[k]=L[i]
                    i+=1
                else:
                    nums[k]=R[j]
                    j+=1
                k+=1
            while i<len(L):
                nums[k]=L[i]
                i+=1
                k+=1
            while j<len(R):
                nums[k]=R[j]
                j+=1
                k+=1
        nums=mergesort(nums,0,len(nums)-1)
        res=[]
        for i,num in enumerate(nums):
            if i>0 and nums[i]==nums[i-1]:
                continue
            i,j=i+1,len(nums)-1
            while i<j:
                total=num+nums[i]+nums[j]
                if total<0:
                    i+=1
                elif total>0:
                    j-=1
                else:
                    res.append([num,nums[i],nums[j]])
                    i+=1
                    while i<j and nums[i]==nums[i-1]:
                        i+=1
        return res


        