class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        L = 0
        arr_sum = sum(arr[:k])
        res = 0
        if arr_sum >= k * threshold: 
            res += 1

        for R in range(k, len(arr)): 
            arr_sum -= arr[L]
            L += 1
            arr_sum += arr[R]
            if arr_sum >= k * threshold: 
                res += 1
        
        return res





        