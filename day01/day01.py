from pathlib import Path
from collections import *
from icecream import ic

# intput format : 'L68' , 'R90' ...
# each line is a separate instruction
# L means turn left, R means turn right
def parse(text):
    lines = text.strip().splitlines()
    parsedData = []
    
    for line in lines:
        direction = line[0]
        value = int(line[1:])
        parsedData.append((direction, value))
        
    return parsedData
    

# Part 1 : Count how many times the dial lands on 0 while following the instructions
def part1(data):
    # 50 is the default value for dial
    dialValue = 50
    zeroCount = 0
    for direction, value in data:
        if direction == 'L':
            dialValue = (dialValue - value) % 100
        elif direction == 'R':
            dialValue = (dialValue + value) % 100
        if dialValue == 0:
            zeroCount += 1
    return dialValue, zeroCount

# Part 2 : Count how many times the dial passes over 0 while following the instructions
def part2(data):
    dialValue = 50
    passOverZeroCount = 0

    for direction, value in data:
        if direction == 'R':
            first_hit = (100 - dialValue) % 100
            if first_hit == 0:
                first_hit = 100
            if value >= first_hit:
                passOverZeroCount += 1 + (value - first_hit) // 100

            dialValue = (dialValue + value) % 100

        elif direction == 'L':
            first_hit = dialValue
            if first_hit == 0:
                first_hit = 100
            if value >= first_hit:
                passOverZeroCount += 1 + (value - first_hit) // 100

            dialValue = (dialValue - value) % 100

    return dialValue, passOverZeroCount

if __name__ == "__main__":
    data = parse(Path("input.txt").read_text())
    ic(part1(data))
    ic(part2(data))