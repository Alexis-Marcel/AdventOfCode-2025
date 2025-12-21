from pathlib import Path
from collections import *
from icecream import ic
from functools import reduce

def parse(text):
    
    return text

# Part 1 : 
# intput format :
# each line is a series of space separated numbers
# except the last line which is a list of operators (e.g., +, *, etc.)
# the numbers and operators with the same index accross lines are related
def part1(data):
    
    lines = data.strip().splitlines()
    oprators = lines[-1].strip().split()
    # A list of couples (numbers, operator)
    parsedData = []
    for i in range(len(oprators)):
        numbers = []
        for line in lines[:-1]:
            num = int(line.strip().split()[i])
            numbers.append(num)
        parsedData.append((numbers, oprators[i]))
        
    totalResult = 0
    for numbers, operator in parsedData:
        result = process_operation(numbers, operator)
        if result is not None:
            totalResult += result
    return totalResult
    

def part2(data: str):
    lines = data.splitlines()
    rows = lines[:-1]
    ops = lines[-1].strip().split() 

    W = max(len(l) for l in rows) if rows else 0
    
    groups = [[]]  # liste de listes de nombres (1 groupe = 1 opérateur)

    for x in range(W):
        s = "".join(row[x] for row in rows).replace(" ", "")
        if s:  # on a un nombre vertical à cette colonne
            groups[-1].append(int(s))
        else:
            groups.append([])

    total = 0
    for i in range(len(ops)):
        result = process_operation(groups[i], ops[i])
        if result is not None:
            total += result
    return total

def process_operation(numbers, operator):
    if operator == '+':
        return sum(numbers)
    elif operator == '*':
        result = 1
        for num in numbers:
            result *= num
        return result
    else:
        return None 

if __name__ == "__main__":
    data = parse(Path("input.txt").read_text())
    ic(part1(data))
    ic(part2(data))
