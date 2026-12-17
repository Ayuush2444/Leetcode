from typing import List
class Solution:
  def longestArithmetic(self, nums: List[int]) -> int:
    total_len = len(nums)
    if total_len <= 2:
      return total_len

    prefix_run = [2] * total_len
    prefix_run[0] = 1
    for idx in range(2, total_len):
      if nums[idx] - nums[idx - 1] == nums[idx - 1] - nums[idx - 2]:
        prefix_run[idx] = prefix_run[idx - 1] + 1

    suffix_run = [2] * total_len
    suffix_run[-1] = 1
    for idx in range(total_len - 3, -1, -1):
      if nums[idx + 1] - nums[idx] == nums[idx + 2] - nums[idx + 1]:
        suffix_run[idx] = suffix_run[idx + 1] + 1

    best_len = max(max(prefix_run), suffix_run[1] + 1, prefix_run[-2] + 1)

    for mid in range(1, total_len - 1):
      best_len = max(best_len, prefix_run[mid - 1] + 1, suffix_run[mid + 1] + 1)
      gap = nums[mid + 1] - nums[mid - 1]
      if gap % 2 == 0:
        step = gap // 2
        merged = 3
        if mid >= 2 and nums[mid - 1] - nums[mid - 2] == step:
          merged += prefix_run[mid - 1] - 1
        if mid <= total_len - 3 and nums[mid + 2] - nums[mid + 1] == step:
          merged += suffix_run[mid + 1] - 1
        best_len = max(best_len, merged)

    return best_len
