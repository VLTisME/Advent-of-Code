import numpy as np
from collections import defaultdict, deque

MAX_N = 1000

a = np.zeros((MAX_N + 5, MAX_N + 5), dtype=int)
rw = np.zeros((MAX_N, 2), dtype=int)
cl = np.zeros((MAX_N, 2), dtype=int)

dx = [-1, 1, 0, 0]
dy = [0, 0, 1, -1]

def BFS():
    dq = deque([(0, 0)])
    a[0, 0] = -1
    while dq:
        x, y = dq.popleft()
        for i in range(0, 4):
            nx = x + dx[i]
            ny = y + dy[i]
            if nx < 0 or nx >= MAX_N or ny < 0 or ny >= MAX_N:
                continue
            if abs(a[nx, ny]) == 1:
                continue
            a[nx, ny] = -1
            dq.append((nx, ny))

def main():
    points = []
    x_cors = []
    y_cors = []
    with open('test.in', 'r') as fin:
        for line in fin:
            points.append([int(num) for num in line.strip().split(r',')])

    for i in range(0, len(points)):
        points[i][0], points[i][1] = points[i][1], points[i][0]

    for point in points:
        x_cors.append(point[0])
        y_cors.append(point[1])

    mx = defaultdict(int)
    my = defaultdict(int)
    dmx = defaultdict(int)
    dmy = defaultdict(int)
    x_cors = sorted(set(x_cors))
    y_cors = sorted(set(y_cors))
    
    for i, v in enumerate(x_cors):
        # print(f"{i + 1} and {v}")
        mx[v] = i + 1
        dmx[i + 1] = v
    for i, v in enumerate(y_cors):
        # print(f"{i + 1} and {v} hehe")
        my[v] = i + 1
        dmy[i + 1] = v
    
    points = [[mx[x], my[y]] for x, y in points]
    
    # print(points)
    rw[:, 0] = MAX_N
    cl[:, 0] = MAX_N
    for point in points:
        rw[point[0]][0] = min(rw[point[0]][0], point[1])
        rw[point[0]][1] = max(rw[point[0]][1], point[1])
        cl[point[1]][0] = min(cl[point[1]][0], point[0])
        cl[point[1]][1] = max(cl[point[1]][1], point[0])
    
    for i in range(1, MAX_N):
        for j in range(rw[i][0], rw[i][1] + 1):
            a[i, j] = 1
        for j in range(cl[i][0], cl[i][1] + 1):
            a[j, i] = 1
    
    BFS()
    
    for i in range(0, MAX_N + 1):
        for j in range(0, MAX_N + 1):
            if a[i, j] == -1:
                a[i, j] = 0
            elif a[i, j] == 0:
                a[i, j] = 1
    
    # for i in range(1, 6):
    #     for j in range(1, 6):
    #         print(a[i, j], end=' ')
    #     print('\n')
    # print('aw\n')
    
    for i in range(1, MAX_N):
        for j in range(1, MAX_N):
            a[i, j] += a[i, j - 1] + a[i - 1, j] - a[i - 1, j - 1]
            
    # for i in range(1, 6):
    #     for j in range(1, 6):
    #         print(a[i, j], end=' ')
    #     print('\n')
    
    max_area = 0
    
    for i in range(0, len(points)):
        for j in range(0, len(points)):
            u, v = points[i]
            x, y = points[j]
            if x < u:
                continue
            full_area = (abs(x - u) + 1) * (abs(y - v) + 1)
            num_on = 0
            if y >= v:
                num_on = a[x, y] + a[u - 1, v - 1] - a[u - 1, y] - a[x, v - 1]
            else:
                num_on = a[x, v] - a[x, y - 1] - a[u - 1, v] + a[u - 1, y - 1]
            # print(f'from {(u, v)} to {(x, y)} has {num_on}')
            if num_on == full_area:
                # print(f'Answers are {(dmx[x], dmy[y])} and {(dmx[u], dmy[v])} or {(x, y)} and {(u, v)} with area = {(abs(dmx[x] - dmx[u]) + 1) * (abs(dmy[y] - dmy[v]) + 1)}')
                max_area = max(max_area, (abs(dmx[x] - dmx[u]) + 1) * (abs(dmy[y] - dmy[v]) + 1))
    
    with open('test.out', 'w') as fout:
        fout.write(str(max_area))
        
if __name__ == '__main__':
    main()