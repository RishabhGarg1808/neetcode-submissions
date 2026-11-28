class Solution:
    def numDecodings(self, s: str) -> int:
        seen = [0] * len(s)
        def rec(n):
            if n == len(s):
                return 1
            if s[n] == '0':
                return 0
            
            if seen[n]:
                return seen[n]
            
            res = rec(n+1)
        
            if n < len(s) -1:
                if (s[n] == '1' or (s[n] == '2' and s[n+1] < '7')):         
                    res += rec(n+2)
            
            seen[n] = res
            return res
        
        return rec(0)

            