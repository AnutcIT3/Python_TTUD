# Chương 5: Đồ thị nâng cao

**Học phần:** Thuật toán và ứng dụng · Mã học phần IT1.118.2 · 02 tín chỉ
**Đơn vị:** Bộ môn Khoa học máy tính, Khoa Công nghệ thông tin, Trường Đại học Giao thông Vận tải

## Mục tiêu

Nắm được các kỹ thuật nâng cao trên đồ thị, biết chọn đúng thuật toán cho từng bài toán thực tế. Đây là chương cuối của học phần.

| Mục | Nội dung | Số tiết |
| --- | --- | --- |
| 5.1 | Disjoint Set / Union-Find | ~0.7 |
| 5.2 | BFS/DFS nâng cao | ~0.7 |
| 5.3 | Sắp xếp topo | ~0.8 |
| 5.4 | Tô màu đồ thị | ~0.8 |

## Mục lục

- [5.1 Disjoint Set / Union-Find](#51-disjoint-set--union-find)
- [5.2 BFS/DFS nâng cao](#52-bfsdfs-nâng-cao)
- [5.3 Sắp xếp topo](#53-sắp-xếp-topo)
- [5.4 Tô màu đồ thị](#54-tô-màu-đồ-thị)
- [Thảo luận](#thảo-luận-chọn-đúng-kỹ-thuật-đồ-thị)
- [Tổng kết](#tổng-kết)

---

## 5.1 Disjoint Set / Union-Find

Quản lý các tập hợp rời nhau, kiểm tra liên thông gần như O(1).

### Ý tưởng và hai thao tác cốt lõi

**Disjoint Set (tập hợp rời nhau):** quản lý một tập các phần tử được chia thành nhiều nhóm không giao nhau. Hỗ trợ 2 thao tác chính:
- `tim(x)`: trả về đại diện của nhóm chứa `x`.
- `hop(x, y)`: gộp 2 nhóm chứa `x` và `y`.

**Hai tối ưu quan trọng:** nén đường đi (path compression) khi tìm, và hợp theo hạng (union by rank) khi hợp. Nhờ đó cả 2 thao tác gần như O(1) khi tính trung bình.

### Cài đặt lớp UnionFind trong Python

```python
class UnionFind:
    def __init__(self, n):
        self.cha = list(range(n))
        self.hang = [0] * n

    def tim(self, x):
        if self.cha[x] != x:
            self.cha[x] = self.tim(self.cha[x])   # nen duong di
        return self.cha[x]

    def hop(self, x, y):
        rx, ry = self.tim(x), self.tim(y)
        if rx == ry:
            return False              # da cung tap hop -> tao chu trinh
        if self.hang[rx] < self.hang[ry]:
            rx, ry = ry, rx
        self.cha[ry] = rx              # hop theo hang
        if self.hang[rx] == self.hang[ry]:
            self.hang[rx] += 1
        return True
```

### Ứng dụng: phát hiện chu trình và đếm thành phần liên thông

```python
dsu = UnionFind(6)
canh = [(0,1), (1,2), (2,0), (3,4)]   # canh (2,0) tao chu trinh

so_thanh_phan = 6
for u, v in canh:
    if dsu.hop(u, v):
        so_thanh_phan -= 1
    else:
        print(f"Canh ({u},{v}) tao chu trinh!")

print("So thanh phan lien thong:", so_thanh_phan)   # 3
```

> **Ứng dụng kinh điển: thuật toán Kruskal.** Kruskal tìm cây khung nhỏ nhất (Minimum Spanning Tree) bằng cách duyệt các cạnh theo trọng số tăng dần, dùng Union-Find để chỉ nhận cạnh không tạo chu trình. Mỗi lần `hop()` thành công là một cạnh được thêm vào cây khung.

---

## 5.2 BFS/DFS nâng cao

BFS đa nguồn và DFS lặp không dùng đệ quy.

### Ví dụ: BFS đa nguồn, bài toán Cam thối (Rotting Oranges)

**BFS đa nguồn:** thay vì bắt đầu từ 1 đỉnh, ta đưa **tất cả** các đỉnh xuất phát vào hàng đợi ngay từ đầu. Lan truyền đồng thời từ nhiều nguồn, vẫn đúng thứ tự "theo từng lớp" như BFS thường.

```python
from collections import deque

def thoi_gian_cam_thoi(luoi):
    n, m = len(luoi), len(luoi[0])
    hang_doi = deque()
    tuoi = 0
    for i in range(n):
        for j in range(m):
            if luoi[i][j] == 2: hang_doi.append((i, j, 0))  # cam thoi
            elif luoi[i][j] == 1: tuoi += 1
    thoi_gian = 0
    while hang_doi:
        i, j, t = hang_doi.popleft()
        thoi_gian = max(thoi_gian, t)
        for di, dj in [(-1,0),(1,0),(0,-1),(0,1)]:
            ni, nj = i+di, j+dj
            if 0<=ni<n and 0<=nj<m and luoi[ni][nj]==1:
                luoi[ni][nj] = 2; tuoi -= 1
                hang_doi.append((ni, nj, t+1))
    return thoi_gian if tuoi == 0 else -1
```

### Ví dụ: DFS lặp, tránh tràn ngăn xếp đệ quy

```python
def dfs_lap(ke, bat_dau):
    da_tham = {bat_dau}
    ngan_xep = [bat_dau]
    thu_tu = []
    while ngan_xep:
        u = ngan_xep.pop()
        thu_tu.append(u)
        for v in ke[u]:
            if v not in da_tham:
                da_tham.add(v)
                ngan_xep.append(v)
    return thu_tu

ke = {0: [1,2], 1: [0,3], 2: [0], 3: [1]}
print(dfs_lap(ke, 0))   # [0, 2, 1, 3]
```

> **Vì sao cần DFS lặp?** Đệ quy DFS thông thường có thể gây `RecursionError` khi đồ thị có hàng chục nghìn đỉnh nối tiếp nhau (Python giới hạn độ sâu ngăn xếp lời gọi, mặc định khoảng 1000). Dùng list làm ngăn xếp tường minh (như trên) tránh hoàn toàn giới hạn này.

### So sánh BFS và DFS khi duyệt đồ thị

| Tiêu chí | BFS (hàng đợi) | DFS (ngăn xếp/đệ quy) |
| --- | --- | --- |
| Thứ tự duyệt | Theo từng "lớp" khoảng cách | Đi sâu hết 1 nhánh rồi mới quay lại |
| Tìm đường đi ngắn nhất | Đúng (đồ thị không trọng số) | Không đảm bảo ngắn nhất |
| Bộ nhớ trong trường hợp xấu | O(bề rộng đồ thị) | O(chiều sâu đồ thị) |
| Ứng dụng tiêu biểu | Cam thối, khoảng cách ngắn nhất | Sắp xếp topo, phát hiện chu trình |

---

## 5.3 Sắp xếp topo

Thứ tự tuyến tính tôn trọng mọi ràng buộc phụ thuộc, dùng thuật toán Kahn.

### Sắp xếp topo là gì?

**Sắp xếp topo (topological sort):** chỉ áp dụng cho đồ thị có hướng **không chu trình** (DAG). Sắp các đỉnh thành 1 dãy sao cho với mọi cạnh `u → v`, `u` luôn đứng trước `v`.

**Thuật toán Kahn (dựa trên BFS):** lặp lại việc lấy ra các đỉnh có bậc vào (in-degree) bằng 0, rồi giảm bậc vào của các đỉnh kề. Nếu không lấy đủ hết đỉnh thì đồ thị có chu trình.

### Cài đặt thuật toán Kahn và ứng dụng lịch học môn

```python
from collections import deque, defaultdict

def sap_xep_topo(so_dinh, danh_sach_canh):
    ke = defaultdict(list)
    bac_vao = [0] * so_dinh
    for u, v in danh_sach_canh:        # canh u -> v: u la tien quyet cua v
        ke[u].append(v)
        bac_vao[v] += 1
    hang_doi = deque(u for u in range(so_dinh) if bac_vao[u] == 0)
    thu_tu = []
    while hang_doi:
        u = hang_doi.popleft()
        thu_tu.append(u)
        for v in ke[u]:
            bac_vao[v] -= 1
            if bac_vao[v] == 0: hang_doi.append(v)
    return thu_tu if len(thu_tu) == so_dinh else None  # None: co chu trinh

mon = {0:"Nhap mon LT", 1:"CTDL", 2:"Thuat toan", 3:"CSDL", 4:"Web"}
print([mon[i] for i in sap_xep_topo(5, [(0,1),(1,2),(0,3),(1,4),(3,4)])])
```

### Phát hiện lịch học không khả thi (có chu trình)

```python
# Mon A can mon B, mon B can mon C, mon C lai can mon A -> vo ly!
tien_quyet_loi = [(0, 1), (1, 2), (2, 0)]
ket_qua = sap_xep_topo(3, tien_quyet_loi)

if ket_qua is None:
    print("Khong the xep lich: chuong trinh hoc co chu trinh phu thuoc!")
else:
    print("Thu tu hoc hop le:", ket_qua)
```

> **Vì sao đây cũng là cách phát hiện chu trình?** Nếu đồ thị có chu trình, sẽ luôn tồn tại một nhóm đỉnh mà bậc vào không bao giờ giảm về 0. Vòng lặp Kahn kết thúc sớm và `thu_tu` không đủ số đỉnh. Đây là cách phát hiện chu trình phổ biến trong đồ thị có hướng, khác với Union-Find (chỉ dùng cho đồ thị vô hướng).

---

## 5.4 Tô màu đồ thị

Gán màu cho đỉnh sao cho 2 đỉnh kề nhau không trùng màu.

### Bài toán tô màu đồ thị

**Tô màu đồ thị:** gán cho mỗi đỉnh một màu sao cho 2 đỉnh có cạnh nối nhau không cùng màu. Số màu ít nhất cần dùng gọi là **sắc số** (chromatic number) của đồ thị.

**Thuật toán tham lam (greedy):** duyệt lần lượt từng đỉnh, gán màu nhỏ nhất chưa bị các đỉnh kề đã tô sử dụng. Không đảm bảo tối ưu tuyệt đối nhưng luôn dùng tối đa (bậc lớn nhất + 1) màu, cài đặt đơn giản, O(V²+E).

### Cài đặt tô màu tham lam và ứng dụng xếp lịch thi

```python
def to_mau_tham_lam(so_dinh, ke):
    mau = [-1] * so_dinh
    for u in range(so_dinh):
        mau_da_dung = {mau[v] for v in ke[u] if mau[v] != -1}
        mau[u] = next(c for c in range(so_dinh) if c not in mau_da_dung)
    return mau

# Dinh = mon thi; canh noi 2 mon co chung sinh vien dang ky
ke = {0: [1,2], 1: [0,2,3], 2: [0,1], 3: [1]}
mau = to_mau_tham_lam(4, ke)
print(mau)                          # [0, 1, 2, 0]
print("So slot thi can dung:", max(mau) + 1)   # 3
```

**Các ứng dụng thực tế khác:**
- Xếp lịch thi/họp không trùng người tham dự.
- Tô màu bản đồ sao cho 2 vùng liền kề khác màu.
- Phân bổ tần số cho các trạm phát sóng di động sao cho các trạm gần nhau không dùng chung tần số.

### Cải tiến: thuật toán Welsh-Powell

Greedy cơ bản tô theo thứ tự đỉnh 0, 1, 2,... nên kết quả phụ thuộc nhiều vào thứ tự đó. **Welsh-Powell** sắp các đỉnh theo **bậc giảm dần** trước khi tô, thường cho số màu ít hơn hẳn trong thực tế.

```python
def to_mau_welsh_powell(so_dinh, ke):
    thu_tu = sorted(range(so_dinh), key=lambda u: -len(ke[u]))  # bac giam dan
    mau = [-1] * so_dinh
    for u in thu_tu:
        mau_da_dung = {mau[v] for v in ke[u] if mau[v] != -1}
        mau[u] = next(c for c in range(so_dinh) if c not in mau_da_dung)
    return mau
```

---

## Thảo luận: chọn đúng kỹ thuật đồ thị

**Bài toán:** Một nền tảng mạng xã hội cần (1) kiểm tra nhanh hai người dùng có cùng một "cụm bạn bè" hay không, (2) lên lịch gửi các chiến dịch email theo đúng thứ tự phụ thuộc giữa các bước, (3) xếp các quảng cáo vào những khung giờ hiển thị sao cho không có 2 quảng cáo cạnh tranh cùng hiển thị một lúc.

| Tác vụ | Kỹ thuật phù hợp |
| --- | --- |
| Kiểm tra cùng cụm bạn bè | Union-Find: kiểm tra liên thông gần O(1) |
| Lịch gửi email theo phụ thuộc | Sắp xếp topo: tôn trọng thứ tự trước/sau |
| Xếp quảng cáo không trùng khung giờ | Tô màu đồ thị: mỗi màu là 1 khung giờ |

---

## Tổng kết

- **Union-Find:** kiểm tra liên thông và phát hiện chu trình gần O(1), nền tảng thuật toán Kruskal.
- **BFS/DFS nâng cao:** BFS đa nguồn lan truyền đồng thời, DFS lặp tránh giới hạn đệ quy Python.
- **Sắp xếp topo:** thuật toán Kahn tìm thứ tự tôn trọng phụ thuộc, phát hiện chu trình trong DAG.
- **Tô màu đồ thị:** thuật toán tham lam gán màu, ứng dụng xếp lịch thi, phân tần số, tô bản đồ.

Đây là chương cuối cùng của học phần Thuật toán và ứng dụng.