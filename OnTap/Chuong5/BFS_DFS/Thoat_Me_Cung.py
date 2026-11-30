#  Cho bản đồ mê cung kích thước $N \times M$ gồm các ký tự:
# .: Đường đi trống
# #: Tường chắn
# S: Vị trí xuất phát
# E: Cửa thoát hiểm
# Mỗi bước chỉ được đi sang 4 ô kề cạnh (trên, dưới, trái, phải). 
# Tìm số bước ít nhất để đi từ S đến E (nếu không thể thoát, in ra -1).
from collections import deque

line1 = input().split()
while not line1:
    line1 = input().split()
n,m = int(line1[0]), int(line1[1])

grid = []
start = end = None # Lưu tọa độ (hàng, cột) của điểm bắt đầu 'S' và kết thúc 'E'

# Đọc bản đồ lưới và tìm vị trí 'S', 'E'
for i in range(n):
    row = input().strip()
    while not row:
        row = input().strip()
    grid.append(row)
    for j in range(m):
        if row[j] == 'S':
            start = (i,j)
        elif row[j] == 'E':
            end = (i,j)

# Mảng lưu số bước ngắn nhất từ 'S' đến ô (i, j); -1 nghĩa là chưa thăm
dist = [[-1]*m for _ in range(n)]
q = deque()

# Khởi tạo trạng thái ban đầu tại điểm 'S'
if start:
    dist[start[0]][start[1]] = 0
    q.append(start)

# 4 hướng di chuyển: Lên (-1, 0), Xuống (1, 0), Trái (0, -1), Phải (0, 1)
dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
ans = -1 # Mặc định là -1 nếu không tìm thấy đường đi tới 'E'

while q:
    r,c = q.popleft() # Lấy ô đầu hàng đợi ra để xét

    # Nếu đã chạm tới đích 'E', đây chắc chắn là đường đi ngắn nhất
    if(r,c) == end:
        ans = dist[r][c]
        break

    # Kiểm tra 4 ô lân cận
    for dr, dc in dirs:
        nr,nc = r+dr,c+dc
        # Kiểm tra điều kiện hợp lệ: trong biên lưới, không phải tường '#', và chưa thăm
        if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] != '#' and dist[nr][nc] == -1:
            dist[nr][nc] = dist[r][c] + 1  # Cập nhật khoảng cách
            q.append((nr, nc))             # Đưa ô mới vào hàng đợi

print(ans)

