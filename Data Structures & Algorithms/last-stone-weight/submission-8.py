from heapq import heappop_max, heappush_max, heapify_max
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapify_max(stones)

        while len(stones) > 1: 
            first = heappop_max(stones)
            second = heappop_max(stones)

            diff = first - second
            if diff > 0: 
                heappush_max(stones, diff)

        return stones[0] if len(stones) == 1 else 0
        


        
        