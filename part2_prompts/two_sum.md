Prompt v1

Generate pytest unit tests that increase branch coverage for:
two_sum(nums: list[int], target: int) -> tuple[int, int]
Behavior:
- Return indices (i, j) with i < j such that nums[i] + nums[j] == target
- If multiple exist, return the first in lexicographic order
- Raise ValueError if no solution exists
Cover:
- No-solution path (raises)
- Duplicates and lexicographic tie-breaking
- Cases where an early complement is used (not just the latest element)
Avoid exact duplicates of existing baseline tests:
- [2,7,11,15], 9 -> (0,1)
- [3,2,4], 6 -> (1,2)
- [3,3], 6 -> (0,1)
- [1,2,3,4,5], 9 -> (3,4)


