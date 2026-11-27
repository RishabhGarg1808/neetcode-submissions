class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        seen = {}

        def rec(n,flag):
            if n >= len(nums) or (flag and n == len(nums) -1):
                return 0
            key = (n,flag)
            if key not in seen:
                seen[key] = max(rec(n+1, flag), nums[n] + rec(n+2,flag or n == 0))
            
            return seen[key]
        

        return max(rec(0,True),rec(1,False))