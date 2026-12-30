from collections import defaultdict
class CountSquares:

    def __init__(self):
        self.ptsCount = defaultdict(int)
        self.pts = []

    
    def add(self, point: List[int]) -> None:
        self.ptsCount[tuple(point)] += 1
        self.pts.append(point)
        
    def count(self, point: List[int]) -> int:
        res = 0
        qx, qy = point
        for x, y in self.pts:
            if abs(qy - y) != abs(qx - x) or x == qx or y == qy:
                continue
            res += self.ptsCount[(x, qy)] * self.ptsCount[(qx, y)]
        return res
        
