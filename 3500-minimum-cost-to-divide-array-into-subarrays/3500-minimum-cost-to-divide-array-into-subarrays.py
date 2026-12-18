from itertools import accumulate
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = list(accumulate(nums, initial=0))
        pref_cost = list(accumulate(cost, initial=0))

        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        for l in range(n - 1, -1, -1):
            suffix_cost = pref_cost[n] - pref_cost[l]
            for r in range(l, n):
                subarray_cost = pref_nums[r + 1] * (pref_cost[r + 1] - pref_cost[l])
                dp[l] = min(dp[l], subarray_cost + k * suffix_cost + dp[r + 1])

        return dp[0]
