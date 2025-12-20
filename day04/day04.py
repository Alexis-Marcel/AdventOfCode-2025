from pathlib import Path
from collections import *
from icecream import ic

# intput format is a grid of @ and .
# @ represents a filled cell, . represents an empty cell
def parse(text):
    lines = text.strip().splitlines()
    parsedData = []
    for line in lines:
        row = [1 if char == '@' else 0 for char in line.strip()]
        parsedData.append(row)
    return parsedData
    


# Part 1 : Find the cell with fewer than 4 filled neighbors (@) in 8 directions and count them
def part1(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    count = 0
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)] # 8 directions
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 0:
                continue
            neighbor_count = 0
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    neighbor_count += 1
            if neighbor_count < 4:
                count += 1   
    return count
                    
            

# Part 2 : if a cell has fewer than 4 filled neighbors, empty it; Repeat until no changes occur. Return the number of removed filled cells.
def part2(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    total_removed = 0
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)] # 8 directions
    
    while True:
        to_empty = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    continue
                neighbor_count = 0
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        neighbor_count += 1
                if neighbor_count < 4:
                    to_empty.append((r, c))
        
        if not to_empty:
            break
        
        for r, c in to_empty:
            grid[r][c] = 0
        total_removed += len(to_empty)
    
    return total_removed

if __name__ == "__main__":
    data = parse(Path("input.txt").read_text())
    ic(part1(data))
    ic(part2(data))
