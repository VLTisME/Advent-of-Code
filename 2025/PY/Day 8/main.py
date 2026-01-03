import numpy as np


MAX_N = 3000

d = np.full(MAX_N, -1)
points = []
edges = []

def find_par(u):
    if d[u] < 0:
        return u
    d[u] = find_par(d[u])
    return d[u]

def merge(u, v):
    if d[u] < d[v]:
        u, v = v, u
    d[v] += d[u]
    d[u] = v

def main():
    with open('test.in', 'r') as fin:
        for line in fin:
            point = [int(num) for num in line.strip().split(r',')]
            points.append(point)
    
    n = len(points)
    for i in range(0, n - 1):
        for j in range(i + 1, n):
            dis = np.linalg.norm(np.array(points[i]) - np.array(points[j]))
            edges.append((dis, i, j))
    
    edges.sort()
    components = n
    for (dis, u, v) in edges:
        pu = find_par(u)
        pv = find_par(v)
        if pu == pv:
            continue
        merge(pu, pv)
        components -= 1
        if components == 1:
            with open('test.out', 'w') as fout:
                fout.write(str(points[u][0] * points[v][0]))
                return


if __name__ == '__main__':
    main()