class MedianFinder:

    def __init__(self):
        # two heaps: small (max-heap, stored negated) and large (min-heap)
        self.small, self.large = [], []

    def addNum(self, num: int) -> None:
        # 1. Always push to small (max-heap, stored negated)
        heapq.heappush(self.small, -num)

        # 2. Keep ordering valid: every num in small <= every num in large
        if self.small and self.large and (-self.small[0] > self.large[0]):
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # 3. Rebalance so size difference is at most 1
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        if len(self.large) > len(self.small):
            return self.large[0]
        return (-self.small[0] + self.large[0]) / 2.0