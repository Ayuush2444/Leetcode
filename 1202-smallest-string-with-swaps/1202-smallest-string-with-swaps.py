from collections import defaultdict
import heapq

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)
        for i, ch in enumerate(s):
            heapq.heappush(groups[find(i)], ch)

        return "".join(heapq.heappop(groups[find(i)]) for i in range(len(s)))
