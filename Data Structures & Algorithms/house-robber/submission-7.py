class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 1: 
            return nums[0]
            
        cache = [nums[0], max(nums[0], nums[1])]
        
        for i in range(2, len(nums)): 
            tmp = cache[1]
            cache[1] = max(nums[i] + cache[0], cache[1])
            cache[0] = tmp
        
        return cache[1]


    



    
