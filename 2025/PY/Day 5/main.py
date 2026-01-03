import re
import numpy as np

def main():
    fresh_ranges = []
    ingredients = []
    
    with open('test.in', 'r') as fin:
        for line in fin:
            line = line.strip()
            if not line:
                continue
            if '-' in line:
                st, en = re.split(r'-', line)
                fresh_ranges.append((int(st), int(en)))
            else:
                ingredients.append(int(line))
    
    fresh_ranges.sort()
    ingredients.sort()
    res = 0
    pos = 0
    n = len(fresh_ranges)
    for i in range(0, len(ingredients)):
        if pos >= n:
            break
        while pos < n and fresh_ranges[pos][1] < ingredients[i]:
            pos += 1
        if pos < n and fresh_ranges[pos][0] <= ingredients[i]:
            res += 1
            
    # Part 2
    st = en = ans = 0
    for rng in fresh_ranges:
        if rng[1] <= en:
            continue
        if rng[0] <= en + 1:
            ans += rng[1] - en
            en = rng[1]
        else:
            st = rng[0]
            en = rng[1]
            ans += en - st + 1
    
    with open('test.out', 'w') as fout:
        fout.write(str(ans))
    
    print(fresh_ranges, ingredients)
if __name__ == '__main__':
    main()