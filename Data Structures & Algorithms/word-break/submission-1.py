class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        wordset = set(wordDict)

        seen = defaultdict(int)

        def rec(i):
            if i >=  len(s):
                return True
            
            if i in seen:
                return seen[i]

            for w in wordset:
                if (i + len(w) <= len(s) and s[i:i+len(w)] == w):
                    if rec(i+len(w)):
                        seen[i+len(w)] = True
                        return True
            
            seen[i] =False
            return False
        
        return rec(0)
