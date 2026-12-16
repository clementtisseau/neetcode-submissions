class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []
        path = []

        def backtrack(start):
            # if "".join(path) == s:            
            # we already know that every element of path is a palindrome
            # we only check if they form the string s
            if start == len(s):
                ans.append(path[:])
                return 
            for i in range(start, len(s)):
                ss = s[start:i+1]
                n = len(ss)
                #if all(ss[k]==ss[(n-1)-k] for k in range(n//2)):    
                # plus rapide en théorie, mais pas en pratique CPython
                if ss == ss[::-1]:
                # if it is a palindrome only, we do the backtrack
                    path.append(ss)
                    backtrack(i+1)
                    path.pop()

        backtrack(0)
        return ans