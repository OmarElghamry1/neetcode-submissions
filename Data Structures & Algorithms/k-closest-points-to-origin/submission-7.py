from heapq import heappush, heappop
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = list()

        for x, y in points: 
            dist = x ** 2 + y ** 2
            heappush(minHeap, (dist, [x, y]))

        results = []
        for _ in range(k): 
            _, xy = heappop(minHeap)
            results.append(xy)

        return results


        