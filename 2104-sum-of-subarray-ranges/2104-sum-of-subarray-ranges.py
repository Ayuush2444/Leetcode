class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_mins(is_max: bool) -> int:
            stack: list[int] = []
            total = 0
            for i in range(n + 1):
                cur = float("inf") if (i == n and is_max) else (float("-inf") if i == n else nums[i])
                while stack and (
                    (nums[stack[-1]] <= cur) if is_max else (nums[stack[-1]] >= cur)
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return total

        return sum_subarray_mins(True) - sum_subarray_mins(False)