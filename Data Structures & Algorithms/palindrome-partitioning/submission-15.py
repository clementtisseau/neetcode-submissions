class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        ans = []
        path = []

        def ispal(ss):
            i,j = 0, len(ss)-1
            while i<j:
                if ss[i]!=ss[j]:
                    return False
                i+=1
                j-=1
            return True

        def backtrack(start):
            if "".join(path) == s:
                ans.append(path[:])
                return
            
            for i in range(start, len(s)):
                if ispal(s[start:i+1]):
                    path.append(s[start:i+1])
                    backtrack(i+1)
                    path.pop()
        
        backtrack(0)
        return ans