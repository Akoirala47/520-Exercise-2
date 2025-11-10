Prompt v1

Generate pytest unit tests to increase branch coverage for unique_paths(m: int, n: int) -> int which:
- Raises ValueError if m <= 0 or n <= 0
- Returns number of unique paths in an m x n grid moving only right or down
Cover: minimal grids (1x1, 1xN, Nx1), small squares (2x2, 3x3), rectangles (2x7, 7x2), invalid inputs (0, negative).
Avoid duplicates of existing tests:
- (3,7) -> 28
- (3,2) -> 3
- (1,10) -> 1
- ValueError for (0,2)

Return a single pytest file with 6–10 tests that target missing branches and boundary conditions.


