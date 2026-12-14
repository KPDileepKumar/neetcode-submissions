class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # freq=[[] for i in range(len(nums)+1)]
        # counter={}
        # for num in nums:
        #     counter[num]=1+counter.get(num,0)
        
        # for key,val in counter.items():
        #     freq[val].append(key)
        # res=[]
        # for i in range(len(freq)-1,0,-1):
        #     for val in freq[i]:
        #         res.append(val)
        #         if len(res)==k:
        #             return res

        counter={}
        for num in nums:
            counter[num]=1+counter.get(num,0)
        heap=[]
        for key,val in counter.items():
            heapq.heappush(heap,(val,key))
            if len(heap)>k:
                heapq.heappop(heap)
            
        res=[]
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
        
            



        
        
        