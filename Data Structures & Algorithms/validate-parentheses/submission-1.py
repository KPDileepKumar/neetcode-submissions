class Solution:
    def isValid(self, s: str) -> bool:
        hashmap={"}":"{",')':'(',']':'['}
        stack=[]
        for bracket in s:
            # if bracket not in hashmap:
            #     stack.append(bracket)
            # elif stack:
            #     if hashmap[bracket]!=stack.pop():
            #         return False
            # else:
            #     return False      
            
            if bracket in hashmap:
                if stack:
                    if hashmap[bracket]!=stack.pop():
                        return False
                else:
                    return False
            else:
                stack.append(bracket)  
        return False if stack else True


        