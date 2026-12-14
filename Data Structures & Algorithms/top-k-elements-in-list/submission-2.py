class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=[[] for i in range(len(nums)+1)]

        counter={}
        for num in nums:
            counter[num]=1+counter.get(num,0)
        print(counter)
        for key,val in counter.items():
            freq[val].append(key)
        print(freq)
        res=[]
        for i in range(len(freq)-1,0,-1):
            for val in freq[i]:
                res.append(val)
                if len(res)==k:
                    return res
        
            



        
        
        