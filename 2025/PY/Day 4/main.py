import numpy as np
from collections import deque

dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]

def main():
    n_row = n_col = 0
    res = 0
    arr = np.full((150, 150), 0)
    sum = np.full((150, 150), 0)
    
    with open('test.in', 'r') as fin:
        for line in fin:
            n_row += 1
            n_col = len(line)
            for p in range(0, n_col):
                if line[p] == '@':
                    arr[n_row][p + 1] = 1
    
    dq = deque()
    visited = set()
    for i in range(1, n_row + 1):
        for j in range(1, n_col + 1):
            for k in range(0, 8):
                ni = i + dx[k]
                nj = j + dy[k]
                if min(ni, nj) < 1 or ni > n_row or nj > n_col:
                    continue
                sum[i][j] += arr[ni][nj]
            if sum[i][j] < 4 and arr[i][j] == 1:
                dq.append((i, j))
                res += 1
                visited.add((i, j))
                print((i, j))
    
    
    while len(dq) != 0:
        u, v = dq.popleft()
        arr[u][v] = 0
        for i in range(0, 8):
            nu = u + dx[i]
            nv = v + dy[i]
            if min(nu, nv) < 1 or nu > n_row or nv > n_col or arr[nu][nv] != 1 or (nu, nv) in visited:
                continue
            sum[nu][nv] -= 1
            if sum[nu][nv] < 4:
                res += 1
                visited.add((nu, nv))
                dq.append((nu, nv))

    with open('test.out', 'w') as fout:
        fout.write(str(res))

if __name__ == '__main__':
    main()