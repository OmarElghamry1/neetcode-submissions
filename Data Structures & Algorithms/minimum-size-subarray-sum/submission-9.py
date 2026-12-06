class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L, summ = 0, 0
        res = float('inf')
        
        for R in range(len(nums)): 
            summ += nums[R]

            while summ >= target: 
                res = min(res, R - L + 1)
                summ -= nums[L]
                L += 1
            
             
        return 0 if res == float('inf') else res
