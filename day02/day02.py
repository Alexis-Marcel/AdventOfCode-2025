from pathlib import Path
from collections import *
from icecream import ic

# intput format : 11-22,95-115,...
# input is a single line of comma separated ranges
def parse(text):
    line = text.strip()
    parts = line.split(',')
    parsedData = []
    for part in parts:
        start, end = map(int, part.split('-'))
        parsedData.append((start, end))
        
    return parsedData
    

# Part 1 : Find all the sequences of digits repeated twice in the ranges and sum them up
def part1(ranges):
    totalSum = 0
    for start, end in ranges:
        for num in range(start, end + 1):
            if isSequenceRepeatedTwice(num):
                totalSum += num
    return totalSum
            
   

def isSequenceRepeatedTwice(num):
    str_num = str(num)
    length = len(str_num)
    if length % 2 != 0:
        return False
    
    mid = length // 2
    if str_num[:mid] == str_num[mid:]:
        return True   
    return False  
        
# Part 2 : Find all the sequences of digits repeated AT LEAST twice in the ranges and sum them up
def part2(data):
    totalSum = 0
    for start, end in data:
        for num in range(start, end + 1):
            if isSequenceRepeatedAtLeastTwice(num):
                totalSum += num
    return totalSum

def isSequenceRepeatedAtLeastTwice(num):
    str_num = str(num)
    length = len(str_num)
    for sub_len in range(1, length // 2 + 1):
        if length % sub_len == 0:
            times = length // sub_len
            substring = str_num[:sub_len]
            if substring * times == str_num:
                return True
    return False

    

if __name__ == "__main__":
    data = parse(Path("input.txt").read_text())
    ic(part1(data))
    ic(part2(data))