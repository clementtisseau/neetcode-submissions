class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return ""
        return "".join(["α".join(strs), "α"])

    def decode(self, s: str) -> List[str]:
        
        strs = []
        word = ""
        for c in s:
            if c == "α":
                strs.append(word)
                word = ""
                continue
            word = "".join([word, c])

        return strs


