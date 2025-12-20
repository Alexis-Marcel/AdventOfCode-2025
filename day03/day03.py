from pathlib import Path
from collections import *
from icecream import ic

# intput format : 123456789
# each digit is a battery
# each line is a banks
def parse(text):
    lines = text.strip().splitlines()
    parsedData = []
    for line in lines:
        batteries = list(map(int, line.strip()))
        parsedData.append(batteries)
    return parsedData
    


# Part 1 : Find the two highest joltage batteries in each bank and sum their joltages as (max1 * 10 + max2)
def part1(banks):
    totalJoltage = 0
    for bank in banks:
        bankSize = len(bank)
        if bankSize >=2:
            max1 = bank[0]
            max2 = bank[1]
            for i in range(1,bankSize-1):
                v1 = bank[i]
                v2 = bank[i+1]
                if(max1 < v1):
                    max1=v1
                    max2= v2
                elif(max2 < v2):
                     max2= v2
            #ic(max1, max2)
            totalJoltage += max1*10 + max2
    return totalJoltage
                    
            

# Part 2 : Find the best subsequence of length 12 in each bank that gives the highest joltage when concatenated
def part2(banks):
    totalJoltage = 0
    voltageLarger= 12
    for bank in banks:
         bestSubseq = best_k_subsequence_max(bank, voltageLarger)
         totalJoltage += int("".join(map(str, bestSubseq)))
    return totalJoltage
    
# Helper function to find the best subsequence of length k that gives the maximum concatenated value
# Uses a greedy approach with a stack
def best_k_subsequence_max(bank, k):
    n = len(bank)
    if k <= 0:
        return []
    if n < k:
        return None 

    stack = []
    to_remove = n - k 

    for x in bank:
        while stack and to_remove > 0 and stack[-1] < x:
            stack.pop()
            to_remove -= 1
        stack.append(x)

    return stack[:k]

if __name__ == "__main__":
    data = parse(Path("input.txt").read_text())
    ic(part1(data))
    ic(part2(data))
