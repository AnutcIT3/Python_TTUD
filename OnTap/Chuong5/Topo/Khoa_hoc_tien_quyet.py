# Chương trình đào tạo có $N$ môn học 
# (đánh số từ $0$ đến $N-1$) 
# và $M$ điều kiện tiên quyết $(a, b)$ 
# nghĩa là để học được môn $a$, 
# sinh viên bắt buộc phải học xong môn $b$ trước 
# (lưu ý chiều cạnh là $b \to a$). 
# Hãy kiểm tra xem sinh viên có thể hoàn thành toàn bộ 
# $N$ môn học hay không 
# (in YES nếu học được hết, in NO nếu có mâu thuẫn vòng tròn).
from collections import deque

line1 = input().split()
while not line1:
    line1 = input().split()
n,m = int(line1[0]), int(line1[1])

# adj[u]: danh sách các môn học có thể mở khóa sau khi hoàn thành môn u
adj = [[] for _ in range(n)]
in_degree = [0] *n            # in_degree[i]: số lượng môn tiên quyết bắt buộc phải học trước môn i

for _ in range(m):
    edge = input().split()
    while not edge:
        edge = input().split()
    a,d = int(edge[0]), int(edge[1])
    # Muốn học a phải học b trước => cạnh hướng b -> a
    adj[b].append(a)
    in_degree[a] += 1 # Tăng số môn tiên quyết của a lên 1

q = deque([i for i in range(n) if in_degree[i] == 0])
learned_cout = 0 # Biến đếm tổng số môn đã hoàn thành

while q:
    u = q.popleft()   # Lấy một môn đã đủ điều kiện ra để học
    learned_cout += 1 # Đánh dấu đã học xong môn u
    
    # Duyệt qua tất cả các môn v phụ thuộc vào môn u
    for v in adj[u]:
        in_degree -= 1
        if in_degree[v] == 0:
            q.append(v)

print("YES" if learned_cout == n else "NO")
