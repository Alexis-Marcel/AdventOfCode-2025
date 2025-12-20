from pathlib import Path

def parse(text: str):
    line = text.strip()
    ranges = []
    for part in line.split(","):
        a, b = map(int, part.split("-"))
        if a > b:
            a, b = b, a
        ranges.append((a, b))
    return merge_ranges(ranges)

def merge_ranges(ranges):
    ranges.sort()
    merged = []
    for a, b in ranges:
        if not merged or a > merged[-1][1] + 1:
            merged.append([a, b])
        else:
            merged[-1][1] = max(merged[-1][1], b)
    return [(a, b) for a, b in merged]

def sum_in_ranges(candidates, ranges):
    # ranges supposés fusionnés et triés
    total = 0
    ranges_i = 0
    ranges_n = len(ranges)
    for n in sorted(candidates):
        while ranges_i < ranges_n and n > ranges[ranges_i][1]:
            ranges_i += 1
        if ranges_i < ranges_n and ranges[ranges_i][0] <= n <= ranges[ranges_i][1]:
            total += n
    return total

def gen_part1_candidates(max_value: int):
    # n = s|s, len(n)=2k, s a k chiffres sans zéro de tête
    candidates = set()
    max_len = len(str(max_value))
    for L in range(2, max_len + 1):
        if L % 2 != 0:
            continue
        k = L // 2
        start = 10 ** (k - 1)
        end = 10 ** k - 1
        for s in range(start, end + 1):
            n = int(f"{s}{s}")
            if n <= max_value:
                candidates.add(n)
    return candidates

def gen_part2_candidates(max_value: int):
    # n = s repeated t times, t>=2, s has k digits without leading zero
    candidates = set()
    max_len = len(str(max_value))
    for L in range(2, max_len + 1):
        for k in range(1, L):  # base length
            if L % k != 0:
                continue
            t = L // k
            if t < 2:
                continue
            s_start = 10 ** (k - 1)
            s_end = 10 ** k - 1
            for s in range(s_start, s_end + 1):
                n = int(str(s) * t)
                if n <= max_value:
                    candidates.add(n)
    return candidates

def part1(ranges):
    max_value = max(b for _, b in ranges)
    candidates = gen_part1_candidates(max_value)
    return sum_in_ranges(candidates, ranges)

def part2(ranges):
    max_value = max(b for _, b in ranges)
    candidates = gen_part2_candidates(max_value)
    return sum_in_ranges(candidates, ranges)

if __name__ == "__main__":
    ranges = parse(Path("input.txt").read_text())
    print(part1(ranges))
    print(part2(ranges))