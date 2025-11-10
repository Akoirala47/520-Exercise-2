def two_sum(nums: list[int], target: int) -> tuple[int, int]:
            seen = {}
            for j, x in enumerate(nums):
                i = seen.get(target - x)
                if i is not None:
                    return (i, j) if i < j else (j, i)
                seen[x] = j
            raise ValueError('no solution')


