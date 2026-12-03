Phân tích và thiết kế: dọn danh sách đơn tại chỗ
1. Input / Output
Hàm	Đầu vào (kiểu dữ liệu)	Trả về khi hợp lệ	Trả về trong các bẫy
is_cancelled	status: str	bool	Bỏ khoảng trắng và không phân biệt hoa thường
remove_cancelled	orders: list[tuple[str, str]]	int: số đơn hủy đã xóa	Không hủy hoặc rỗng: 0; toàn bộ hủy: n; hủy liền nhau vẫn xóa đủ
keep_last	orders: list, k: int	int: số đơn cũ đã bỏ	k >= n: 0; k <= 0: xóa hết, trả n
cleanup_message	orders: list[tuple[str, str]], k: int	str: thông báo số đơn hủy, đơn cũ và đơn còn lại	Xử lý các bẫy của hai hàm trên, kể cả list rỗng


Cả ba hàm dọn giữ nguyên đối tượng list. Không yêu cầu xử lý kiểu dữ liệu sai ngoài đặc tả.
2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch
Giả sử bản cũ dùng for order in orders và orders.remove(order) khi gặp đơn hủy. Viết tắt GF1 thành 1, tương tự các mã khác.
Chỉ số đọc	Đơn	Xử lý	List sau bước	Số tham chiếu dịch
0	1	Giữ	1,2,3,4,5,6,7	0
1	2	Xóa	1,3,4,5,6,7	5
2	4	Giữ	1,3,4,5,6,7	0
3	5	Giữ	1,3,4,5,6,7	0
4	6	Xóa	1,3,4,5,7	1


GF3 dịch về chỉ số 1 sau khi GF2 bị xóa, nhưng vòng lặp đã chuyển sang chỉ số 2 nên bỏ sót GF3. Tổng số tham chiếu dịch thực tế là 5 + 1 = 6, chưa tính tìm kiếm của remove. Kết quả sai vì chỉ xóa 2 đơn.
3. Cách dọn một lượt; chạy tay ví dụ
Dùng read để đọc từng đơn và write để ghi đơn hợp lệ. Nếu đơn hủy thì bỏ qua, nếu không thì gán orders[write] = orders[read] rồi tăng write. Luôn có write <= read nên không ghi đè đơn chưa đọc.
Bước	Chỉ số đọc	Chỉ số ghi sau bước	List (mã GF viết tắt)
Ban đầu	-	0	1,2,3,4,5,6,7
Giữ GF1	0	1	1,2,3,4,5,6,7
Bỏ GF2	1	1	1,2,3,4,5,6,7
Bỏ GF3	2	1	1,2,3,4,5,6,7
Giữ GF4	3	2	1,4,3,4,5,6,7
Giữ GF5	4	3	1,4,5,4,5,6,7
Bỏ GF6	5	3	1,4,5,4,5,6,7
Giữ GF7	6	4	1,4,5,7,5,6,7
Xóa đuôi	-	4	1,4,5,7


del orders[write:] xóa 3 tham chiếu thừa, không dồn các phần tử còn lại. Tổng quát xóa m = n - write tham chiếu, tốn O(m), không làm đổi O(n) của cả hàm. Trả về 7 - 4 = 3.
4. keep_last có ghi đè không?
Với [GF1, GF4, GF5, GF7], k = 3, start = 4 - 3 = 1. Gán lần lượt từ trái sang phải:
- i = 0: [GF4, GF4, GF5, GF7]
- i = 1: [GF4, GF5, GF5, GF7]
- i = 2: [GF4, GF5, GF7, GF7]
- del orders[3:]: [GF4, GF5, GF7]. Trả về 1.
Vị trí ghi i nhỏ hơn vị trí đọc start + i nên không ghi đè phần chưa đọc.
Kiểm tra cách tạo list mới
from loc_don import is_cancelled

def bad_filter(orders):
    same = orders
    orders = [o for o in orders if not is_cancelled(o[1])]
    print(same is orders)  # False

orders = [('A', 'DONE'), ('B', 'CANCELLED')]
bad_filter(orders)
print(orders)  # [('A', 'DONE'), ('B', 'CANCELLED')]
Cách này chỉ đổi biến cục bộ sang list mới, list bên ngoài vẫn giữ đơn hủy. Không đáp ứng yêu cầu tại chỗ.
5. Bộ dữ liệu thử
D = DONE, C = CANCELLED. Các dòng dùng cleanup_message, ghi kết quả theo dạng (số hủy, số cũ, số còn; mã còn lại; cùng list).
Dữ liệu	Kết quả mong đợi	Kết quả chạy thật
7 đơn mẫu, k=3	3,1,3; GF4 GF5 GF7; True	3,1,3; GF4 GF5 GF7; True
[A:D], k=5	0,0,1; A; True	0,0,1; A; True
[A:C,B:cancelled], k=2	2,0,0; rỗng; True	2,0,0; rỗng; True
[], k=3	0,0,0; rỗng; True	0,0,0; rỗng; True
[A:D], k=0	0,1,0; rỗng; True	0,1,0; rỗng; True
[A:D], k=-4	0,1,0; rỗng; True	0,1,0; rỗng; True
[A:D], k=1	0,0,1; A; True	0,0,1; A; True
200.000 đơn mẫu, k=1000	66667,132333,1000; đầu GF198500, cuối GF199999	Khớp, đạt test giới hạn 1 giây


6. Độ phức tạp
Cách	Thời gian	Bộ nhớ phụ ở mức thuật toán
Bản cũ	O(n²) trường hợp xấu nhất do tìm và dồn nhiều lần	O(1)
remove_cancelled	O(n)	O(1)
keep_last	O(1) nếu k >= n; O(n) nếu k <= 0; O(k + (n-k)) = O(n) nếu 0 < k < n	O(1)
cleanup_message	O(n)	O(1)


Giả sử độ dài trạng thái bị giới hạn. Bộ nhớ phụ O(1) là xét biến và cấu trúc dữ liệu do thuật toán tạo. CPython có thể dùng bộ đệm tạm O(m) tham chiếu khi xóa lát cắt m phần tử; vì vậy không khẳng định bộ nhớ thực thi tuyệt đối O(1). Không tạo list đơn hàng mới.

Kiểm thử: python loc_don.py khớp cả 4 dòng mẫu; pytest -q: 7 passed in 0.28s trên môi trường kiểm tra.