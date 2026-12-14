class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        res = 0
        win = {}
        cnt = 0
        for R in range(len(s)): 
            win[s[R]] = 1 + win.get(s[R], 0)
            cnt = max(win[s[R]], cnt)
            if (R - L + 1) - cnt > k: 
                win[s[L]] -= 1
                L += 1
            
            res = max(res, R - L + 1)
        
        return res






    




            



        