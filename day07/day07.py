from pathlib import Path
from collections import *
from icecream import ic
from functools import reduce
from collections import defaultdict



# intput format : a grid with empty cells, splitter cells, start cell and beam cells
def parse(text):
    lines = text.strip().splitlines()
    parsedData = []
    for line in lines:
        row = [char for char in line.strip()]
        parsedData.append(row)
    return parsedData

# Part 1 : 
def part1(grid):
    numberSteps = len(grid)
    totalSplit = 0
    for step in range(numberSteps - 1):
        grid, split = process_step(grid, step)
        totalSplit += split
    return totalSplit
    
def process_step(grid, step):
    splitCount = 0
    for r in range(len(grid[step])):
        cell = grid[step][r]
        if cell == 'S' or cell == '|':
            underCell = grid[step + 1][r]
            if underCell == '.':
                grid[step + 1][r] = '|'
            elif underCell == '^':
                grid[step + 1][r-1] = '|'
                grid[step + 1][r+1] = '|'
                splitCount += 1
    
    return grid, splitCount
         
def part2(grid):
    start = grid[0].index('S')

    ways = defaultdict(int)
    ways[start] = 1

    for step in range(len(grid) - 1):
        ways = process_step_quantum(grid, step, ways)

    return sum(ways.values())

def process_step_quantum(grid, step, ways):
    next_ways = defaultdict(int)

    for r, cnt in ways.items():
        if cnt == 0:
            continue

        underCell = grid[step + 1][r]

        if underCell == '.':
            next_ways[r] += cnt

        elif underCell == '^':
            next_ways[r - 1] += cnt
            next_ways[r + 1] += cnt

        else:
            next_ways[r] += cnt

    return next_ways


if __name__ == "__main__":
    data = parse(Path("input.txt").read_text())
    ic(part1(data))
    ic(part2(data))
