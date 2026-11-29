
    
class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        px, py = self.find(x), self.find(y)
        if px == py:
            return
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
        elif self.rank[px] > self.rank[py]:
            self.parent[py] = px
        else:
            self.parent[py] = px
            self.rank[px] += 1


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = UnionFind(n)
        result = []

        for u, v in requests:
            pu, pv = uf.find(u), uf.find(v)
            if pu == pv:
                result.append(True)
                continue

            can_merge = True
            for x, y in restrictions:
                px, py = uf.find(x), uf.find(y)
                if (pu == px and pv == py) or (pu == py and pv == px):
                    can_merge = False
                    break

            if can_merge:
                uf.union(pu, pv)
            result.append(can_merge)

        return result
