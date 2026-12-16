class Solution:

    #[], [""], ["#"]

    def encode(self, strs: List[str]) -> str:
        strs = [str(len(s)) + "é" + s for s in strs]
        return "".join(strs)

    def decode(self, s: str) -> List[str]:
        strs = []

        word = ""
        i = 0
        count = 0
        while i < len(s):
            
            while s[i].isnumeric():
                count = count*10 + int(s[i])
                i += 1
                continue

            if s[i] == "é":
                for _ in range(i+1, i+1+count):
                    i += 1
                    word += s[i]
                strs.append(word)
                word = ""
                count = 0
                i += 1
        return strs
            
