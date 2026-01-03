from collections import deque
import numpy as np

MAX_N = 3000

a = np.full((MAX_N, MAX_N), '-')
dp = np.full((MAX_N, MAX_N), 0)

def main():
    pos_S = (0, 0)
    n = m = 0
    with open('test.in', 'r') as fin:
        for line in fin:
            line = line.strip()
            n += 1
            m = len(line)
            for i in range(0, len(line)):
                a[n][i + 1] = line[i]
                if line[i] == 'S':
                    pos_S = (n, i + 1)
    
    res = 0
    dq = deque()
    visited = set()
    dq.append((pos_S[0], pos_S[1]))
    dp[pos_S[0]][pos_S[1]] = 1
    
    while dq:
        (u, v) = dq.popleft()
        if u > n or v < 1 or v > m:
            continue
        if a[u + 1][v] == '^':
            dp[u + 1][v - 1] += dp[u][v]
            dp[u + 1][v + 1] += dp[u][v]
            if (u + 1, v - 1) not in visited:
                visited.add((u + 1, v - 1))
                dq.append((u + 1, v - 1))
            if (u + 1, v + 1) not in visited:
                visited.add((u + 1, v + 1))
                dq.append((u + 1, v + 1))
        elif a[u + 1][v] == '.':
            dp[u + 1][v] += dp[u][v]
            if (u + 1, v) not in visited:
                visited.add((u + 1, v))
                dq.append((u + 1, v))
    
    for i in range(1, m + 1):
        res += dp[n][i]
    
    with open('test.out', 'w') as fout:
        fout.write(str(res))
    
if __name__ == '__main__':
    main()