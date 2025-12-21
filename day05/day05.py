from pathlib import Path
from collections import *
from icecream import ic

# intput format is in two part
# first part : each line is a range, e.g., 11-22
# second part : each line is a number
# the two parts are separated by a blank line
def parse(text):
    parts = text.strip().split("\n\n")
    range_lines = parts[0].strip().splitlines()
    number_lines = parts[1].strip().splitlines()
    
    ranges = []
    for line in range_lines:
        start, end = map(int, line.strip().split('-'))
        ranges.append((start, end))
        
    numbers = [int(line.strip()) for line in number_lines]
    
    return (ranges, numbers)
    


# Part 1 : Count how many ingredients fall within at least one of the given ranges
def part1(data):
    ranges, ingredients = data
    countFresh = 0
    for ingredient in ingredients:
        for range in ranges:
            start, end = range
            if ingredient>=start and ingredient<=end:
                countFresh +=1
                break
    return countFresh
                    
            

# Part 2 : Determine the total number of possible ingredients that can be formed from the given ranges. Ranges may overlap.
def part2(data):
    ranges, _ = data
    merged_ranges = merge_ranges(ranges)
    total_count = 0
    for start, end in merged_ranges:
        total_count += (end - start + 1)
    return total_count

# Helper function to merge overlapping ranges
def merge_ranges(ranges):
    if not ranges:
        return []
    
    # Sort ranges by start value
    ranges.sort(key=lambda x: x[0])
    
    merged = []
    current_start, current_end = ranges[0]
    
    for start, end in ranges[1:]:
        if start <= current_end:  # Overlap
            current_end = max(current_end, end)
        else:
            merged.append((current_start, current_end))
            current_start, current_end = start, end
            
    merged.append((current_start, current_end))
    return merged
    

if __name__ == "__main__":
    data = parse(Path("input.txt").read_text())
    ic(part1(data))
    ic(part2(data))
