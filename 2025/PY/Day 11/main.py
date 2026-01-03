import re
import numpy as np
from collections import defaultdict, deque

MAX_N = 1000
dp = np.zeros((MAX_N, 4), dtype=int)

mp = defaultdict(int)
mpw = defaultdict(str)

class Graph():
    def __init__(self):
        self.graph = defaultdict(list)
        self.deg_in = defaultdict(int)
        
    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.deg_in[v] += 1
    
    def BFS(self, n: int, start: int):
        dq = deque([])
        for u in range(1, n + 1):
            if self.deg_in[u] == 0:
                dq.append(u)
        dp.fill(0)
        dp[start][0] = 1
        while dq:
            u = dq.popleft()
            # print(u, dp[u])
            for v in self.graph[u]:
                if v == mp['dac']: # 1
                    dp[v][1] += dp[u][1] + dp[u][0]
                    dp[v][3] += dp[u][2] + dp[u][3]
                elif v == mp['fft']: # 2
                    dp[v][2] += dp[u][2] + dp[u][0]
                    dp[v][3] += dp[u][1] + dp[u][3]
                else:
                    dp[v][0] += dp[u][0]
                    dp[v][1] += dp[u][1]
                    dp[v][2] += dp[u][2]
                    dp[v][3] += dp[u][3]
                self.deg_in[v] -= 1
                if self.deg_in[v] == 0:
                    dq.append(v)
        
            
def main():
    g = Graph()
    n = 0
    with open('test.in', 'r') as fin:
        for line in fin:
            parts = line.strip().split()
            parts[0] = parts[0].replace(':', '')
            if mp[parts[0]] == 0:
                n += 1
                mp[parts[0]] = n
                mpw[n] = parts[0]
            for i in range(1, len(parts)):
                if mp[parts[i]] == 0:
                    n += 1
                    mp[parts[i]] = n
                    mpw[n] = parts[i]
                g.add_edge(mp[parts[0]], mp[parts[i]])
    svr = mp['svr']
    out = mp['out']
    g.BFS(n, svr)
    
    with open('test.out', 'w') as fout:
        fout.write(str(dp[out][3]))
    
if __name__ == '__main__':
    main()