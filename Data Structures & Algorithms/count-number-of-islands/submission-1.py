class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # BRUTE FORCE
        if not grid or not grid[0]:
            return 0
        
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        islands = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "1":
                    continue

                islands += 1

                # top_left = (r, c)
                # visited.add((r, c))
                stack = [(r, c)]
                grid[r][c] = "0"

                while stack:
                    x, y = stack.pop()
                    # top_left = min(top_left, (x, y))
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        
                        if (0 <= nx < rows and
                            0 <= ny < cols and
                            grid[nx][ny] == "1"):
                            # and (nx, ny) not in visited):
                            
                            # visited.add((nx, ny))
                            grid[nx][ny] = "0"
                            stack.append((nx, ny))

                # if (r, c) == top_left:
                #     islands += 1

        return islands