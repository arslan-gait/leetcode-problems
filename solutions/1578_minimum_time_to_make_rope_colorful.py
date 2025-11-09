class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        n = len(colors)
        ans = 0
        prev = 0
        i = 1

        while True:
            # move window until we find equal colors
            while i < n and colors[prev] != colors[i]:
                prev = i
                i += 1

            # it is the end
            if i == n:
                return ans

            if neededTime[i] > neededTime[prev]:
                ans += neededTime[prev]
                prev = i
            else:
                ans += neededTime[i]

            i += 1
