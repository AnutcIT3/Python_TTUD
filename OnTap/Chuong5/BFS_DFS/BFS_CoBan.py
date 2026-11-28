# Cho đồ thị vô hướng gồm $N$ đỉnh ($1 \dots N$) và $M$ cạnh. 
# Hãy tìm độ dài đường đi ngắn nhất (tính theo số cạnh) 
# từ đỉnh $S$ đến đỉnh $T$ và in ra đường đi đó. 
# Nếu không có đường đi, in ra -1
from collections import deque

line1 = input().split()
while not line1:
    line1 = input().split()

# n: số đỉnh, m: số cạnh, s: đỉnh xuất phát, t: đỉnh đích
n,m,s,t = int(line1[0]), int(line1[1]), int(line1[2]), int(line1[3])

# Tạo danh sách kề cho n đỉnh (đánh số từ 1 đến n)
adj = [[] for _ in range(n+1)]
for _ in range(m):
    edge = input().split()
    while not edge:
        edge = input().split()
    u,v = int(edge[0]), int(edge[1])
    adj[u].append(v)
    adj[v].append(u)
dist = [-1] * (n+1)
trace = [-1] * (n+1)

dist[s] = 0
q = deque([s])

while q:
    u = q.popleft()
    if u == t:
        break
    for v in adj[u]:
        if dist[v] == -1:
            dist[v] = dist[u] + 1
            trace[v] = u
            q.append(v)

if dist[t] == -1:
    print(-1)
else:
    print(dist[t])
    path = []
    curr = t
    while curr != -1:
        path.append(curr)
        curr = trace[curr]
    path.reverse()
    print(*path)