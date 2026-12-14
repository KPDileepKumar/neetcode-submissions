class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter=Counter(nums)
        resList=sorted(counter.items(),key=lambda item:item[1],reverse=True)
        res=[]
        for i in range(k):
            res.append(resList[i][0])
        return res
        # return list(resList.keys())[:k]
        