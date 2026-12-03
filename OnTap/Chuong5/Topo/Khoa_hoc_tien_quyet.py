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

# 1. ĐỌC DỮ LIỆU ĐẦU VÀO
# Bỏ qua các dòng trống thừa (nếu có) trước khi đọc dòng đầu tiên
line1 = input().split()
while not line1:
    line1 = input().split()

# n: tổng số môn học (đánh số từ 0 đến n - 1), m: số cặp điều kiện tiên quyết
n, m = int(line1[0]), int(line1[1])

# 2. DỰNG ĐỒ THỊ CÓ HƯỚNG VÀ TÍNH BÁN BẬC VÀO (IN-DEGREE)
# adj[u]: danh sách các môn học có thể mở khóa sau khi hoàn thành môn u
adj = [[] for _ in range(n)]
# in_degree[i]: số lượng môn tiên quyết bắt buộc phải học trước môn i
in_degree = [0] * n

for _ in range(m):
    edge = input().split()
    while not edge:
        edge = input().split()
    a, b = int(edge[0]), int(edge[1])
    
    # Muốn học a phải học b trước => tạo cạnh có hướng b -> a
    adj[b].append(a)
    in_degree[a] += 1  # Tăng số môn tiên quyết của a lên 1

# 3. KHỞI TẠO HÀNG ĐỢI VỚI CÁC MÔN KHÔNG CÓ ĐIỀU KIỆN TIÊN QUYẾT
# Đưa tất cả các môn có in_degree == 0 (có thể học ngay từ đầu) vào hàng đợi
q = deque([i for i in range(n) if in_degree[i] == 0])
learned_count = 0  # Biến đếm tổng số môn đã hoàn thành

# 4. CHẠY THUẬT TOÁN KAHN (SẮP XẾP TOPO)
while q:
    u = q.popleft()      # Lấy một môn đã đủ điều kiện ra để học
    learned_count += 1   # Đánh dấu đã học xong môn u
    
    # Duyệt qua tất cả các môn v phụ thuộc vào môn u
    for v in adj[u]:
        in_degree[v] -= 1        # Giảm số điều kiện tiên quyết còn thiếu của v đi 1
        if in_degree[v] == 0:    # Nếu v đã hoàn thành toàn bộ môn tiên quyết
            q.append(v)          # Đưa v vào hàng đợi để chuẩn bị học

# 5. IN KẾT QUẢ
# Nếu học được đủ cả n môn (không có vòng lặp phụ thuộc/chu trình) -> YES, ngược lại -> NO
print("YES" if learned_count == n else "NO")
