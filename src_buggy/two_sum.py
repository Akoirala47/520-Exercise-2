def two_sum(nums: list[int], target: int) -> tuple[int, int]:
            # BUG: incorrectly updates seen after check causing wrong pair ordering on duplicates
            seen = {}
            for j, x in enumerate(nums):
                seen[x] = j  # should update after checking complement
                i = seen.get(target - x)
                if i is not None and i < j:
                    # BUG: returns reversed pair order sometimes
                    return (j, i)
            raise ValueError('no solution')


