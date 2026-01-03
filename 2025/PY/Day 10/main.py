import re
import numpy as np
from collections import defaultdict, deque

MAX_N = 1024

pattern = r"^(\[.+?\])\s+((.+?))\s(\{.+?\})$"

DP = np.full(MAX_N, -1)

class Graph:
    def __init__(self):
        self.graph = defaultdict(int)
        
    def BFS(self, en: int, acts: list) -> int:
        DP.fill(-1)
        DP[0] = 0
        dq = deque([0])
        while dq:
            msk = dq.popleft()
            if msk == en:
                return DP[msk]
            for act in acts:
                new_msk = msk ^ act
                if DP[new_msk] == -1:
                    DP[new_msk] = DP[msk] + 1
                    dq.append(new_msk)


def parse_line(line: str) -> tuple[str, str, str]:
    match = re.match(pattern, line)
    if match:
        part1 = match.group(1)
        part2 = match.group(2)
        part3 = match.group(3)
        return part1, part2, part3
    else:
        return None, None, None    

def main():
    states = []
    actions = []
    requirements = []
    with open('test.in', 'r') as fin:
        for line in fin:
            state, action, requirement = parse_line(line)
            states.append(state)
            actions.append(action)
            requirements.append(requirement)
    n = len(states)
    # turn into numerical values
    for i in range(0, n):
        idx = 0
        num = 0
        for j in range(0, len(states[i])):
            if states[i][j] == '.':
                idx += 1
            elif states[i][j] == '#':
                num += (1 << idx)
                idx += 1
        states[i] = num
    
    tmp_list = []
    for action in actions:
        action = action.replace('(', '')
        action = action.replace(')', '')
        action = re.split(r'\s+', action)
        action = [re.split(r',', act) for act in action]
        buttons = []
        for button in action:
            num = 0
            for x in button:
                num += (1 << int(x))
            buttons.append(num)
        tmp_list.append(buttons)
    actions = tmp_list
    
    res = 0
    G = Graph()
    for i in range(0, n):
        en, acts = states[i], actions[i]
        res += G.BFS(en, acts)
    
    with open('test.out', 'w') as fout:
        fout.write(str(res))

if __name__ == '__main__':
    main()