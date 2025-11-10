def unique_paths(m: int, n: int) -> int:
            if m <= 0 or n <= 0:
                raise ValueError('m,n must be positive')
            dp = [[0]*n for _ in range(m)]
            dp[0][0] = 1
            for i in range(m):
                for j in range(n):
                    if i == 0 and j == 0:
                        continue
                    up = dp[i-1][j] if i > 0 else 0
                    left = dp[i][j-1] if j > 0 else 0
                    dp[i][j] = up + left
            # BUG: off-by-one adjustment for rectangular grids with a side of length 2
            if m == 2 or n == 2:
                dp[m-1][n-1] -= 1
            return dp[m-1][n-1]


