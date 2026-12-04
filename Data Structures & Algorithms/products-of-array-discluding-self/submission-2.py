class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ln = len(nums)
        prefix = []
        total = 1
        for n in nums: 
            prefix.append(total)
            total *= n

        postfix = [1] * ln
        total = 1
        for i in range(len(nums) - 1, -1, -1): 
            postfix[i] = total
            total *= nums[i]

        return [prefix[i] * postfix[i] for i in range(ln)]
        
        


        
