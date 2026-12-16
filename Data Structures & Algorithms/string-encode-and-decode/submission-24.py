class Solution:

    #[], [""], ["#"]

    def encode(self, strs: List[str]) -> str:
        strs = [str(len(s)) + "é" + s for s in strs]
        return "".join(strs)

    def decode(self, s: str) -> List[str]:
        strs = []

        word = ""
        i = 0
        
        while i < len(s):
            count = 0
            while s[i].isdigit():
                count = count*10 + int(s[i])
                i += 1

            i += 1 # saute le é            

            strs.append(s[i:i+count])
            i += count
            
        return strs
            
