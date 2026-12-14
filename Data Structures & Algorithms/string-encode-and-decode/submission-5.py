class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString=""
        for s in strs:
            encodedString+=str(len(s))+"#"+s
        return encodedString


    def decode(self, s: str) -> List[str]:
        i=0
        res=[]
        j=i
        while i<len(s):
            while s[j]!="#":
                j+=1

            length=int(s[i:j])
            i=j+1
            j=i+length

            res.append(s[i:j])
            i=j

            
        return res

