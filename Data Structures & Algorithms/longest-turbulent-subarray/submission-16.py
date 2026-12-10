class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1 # we count elements
        cnt = 0
        sign = -1
        
        for i in range(len(arr) - 1): 
            if arr[i] > arr[i + 1]: 
                cnt = cnt + 1 if sign == 1 else 2
                sign = 0
            
            elif arr[i] < arr[i + 1]: 
                cnt = cnt + 1 if sign == 0 else 2
                sign = 1
            
            else: 
                cnt = 0
                sign = -1

            res = max(res, cnt)
        
        return res










            


        