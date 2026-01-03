import re
import numpy as np
from collections import defaultdict, deque
from scipy.optimize import milp, LinearConstraint, Bounds

MAX_N = 1024

pattern = r"^(\[.+?\])\s+(\(.+?\))\s+(\{.+?\})$"

def parse_line(line: str) -> tuple[str, str, str]:
    match = re.match(pattern, line)
    if match:
        part1 = match.group(1)
        part2 = match.group(2)
        part3 = match.group(3)
        return part1, part2, part3
    else:
        return None, None, None
    
def solve(B, j):
    """
    Find x such xB = j, and sum of x's elements is smallest
    """
    B = np.array(B)
    j = np.array(j)
    n, m = B.shape
    c = np.ones(n)
    A_eq = B.T
    b_eq = j.flatten()
    constraints = LinearConstraint(A_eq, lb = b_eq, ub = b_eq)
    integrality = np.ones(n)
    bounds = Bounds(lb = 0, ub = np.inf)
    res = milp(c = c, constraints = constraints, integrality = integrality, bounds = bounds)
    
    if res.success:
        return np.sum(np.round(res.x).astype(int))
    return 0

def main():
    states = []
    buttons = []
    requirements = []
    num_bulb = []
    with open('test.in', 'r') as fin:
        for line in fin:
            state, button, requirement = parse_line(line)
            states.append(state)
            buttons.append(button)
            requirements.append(requirement)
    num_test = len(states)
    # turn into numerical values
    for i in range(num_test):
        idx = 0
        num = 0
        for j in range(len(states[i])):
            if states[i][j] == '.':
                idx += 1
            elif states[i][j] == '#':
                num += (1 << idx)
                idx += 1
        states[i] = num
        num_bulb.append(idx)
    
    tmp_list = []
    for i, button in enumerate(buttons):
        button = button.replace('(', '')
        button = button.replace(')', '')
        button = re.split(r'\s+', button)
        button = [re.split(r',', act) for act in button]
        chain = []
        for tog in button:
            num = [0] * num_bulb[i]
            for x in tog:
                num[int(x)] = 1
            chain.append(num)
        tmp_list.append(chain)
    buttons = tmp_list
    
    for i in range(num_test):
        requirements[i] = requirements[i].replace('}', '')
        requirements[i] = requirements[i].replace('{', '')
        requirements[i] = requirements[i].split(',')
        requirements[i] = [int(cnt) for cnt in requirements[i]]
        
    # print(buttons[0], '\n', requirements[0])
        
    res = 0
    for test in range(num_test):
        res += solve(buttons[test], requirements[test])

    with open('test.out', 'w') as fout:
        fout.write(str(res))

if __name__ == '__main__':
    main()