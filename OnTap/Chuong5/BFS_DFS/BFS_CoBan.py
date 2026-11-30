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
    # Vì là đồ thị vô hướng nên nối cạnh cả 2 chiều
    adj[u].append(v)
    adj[v].append(u)

# dist[i]: lưu khoảng cách ngắn nhất từ s đến i 
# (-1 nghĩa là chưa thăm / chưa tới được)
dist = [-1] * (n+1)

# trace[i]: lưu đỉnh đứng ngay trước i 
# trên đường đi ngắn nhất để truy vết
trace = [-1] * (n+1)

dist[s] = 0         # Khoảng cách từ s đến chính nó bằng 0
q = deque([s])      # Đưa đỉnh xuất phát s vào hàng đợi

# CHẠY THUẬT TOÁN LOANG BFS
while q:
    u = q.popleft() # Lấy đỉnh ở đầu hàng đợi ra để xét

    # Nếu đã chạm tới đỉnh đích t thì dừng sớm 
    # (vì BFS luôn tìm ra đường ngắn nhất đầu tiên)
    if u == t:
        break

    # Duyệt qua tất cả các đỉnh v kề với u
    for v in adj[u]:
        if dist[v] == -1:               # Nếu đỉnh v chưa được thăm
            dist[v] = dist[u] + 1       # Cập nhật khoảng cách
            trace[v] = u                # Lưu vết đỉnh cha của v là u
            q.append(v)                 # Đẩy v vào cuối hàng đợi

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