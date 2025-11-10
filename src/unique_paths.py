def unique_paths(m: int, n: int) -> int:
            if m <= 0 or n <= 0:
                raise ValueError('m,n must be positive')
            dp = [[1]*n for _ in range(m)]
            for i in range(1, m):
                for j in range(1, n):
                    dp[i][j] = dp[i-1][j] + dp[i][j-1]
            return dp[m-1][n-1]


