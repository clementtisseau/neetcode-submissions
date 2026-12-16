class Solution:

    #[], [""], ["#"]

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for s in strs: 
            ans += s + "é"
        return ans

    def decode(self, s: str) -> List[str]:
        strs = []
        word = ""
        for c in s:
            if c == "é":
                strs.append(word)
                word = ""
                continue
            word += c
        
        return strs