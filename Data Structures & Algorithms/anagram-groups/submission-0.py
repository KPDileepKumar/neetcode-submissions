class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap=defaultdict(list)

        for s in strs:
            strArray=[0]*26
            for c in s:
                strArray[ord(c)-ord('a')]+=1
            hashmap[tuple(strArray)].append(s)
        res=[]
        for val in hashmap.values():
            res.append(val)
        return res


        