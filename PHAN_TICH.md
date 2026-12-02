# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem danh sách | Không cần nhập; dùng danh sách đơn hiện tại | In từng đơn kèm số thứ tự; cuối cùng in Tổng: <số đơn> đơn, thu hộ <tổng tiền> | Nếu danh sách rỗng, in Danh sách đơn đang trống. và tổng 0 đơn, 0đ |
| 2. Thêm đơn | Mã đơn, người nhận, quận, tiền thu hộ (đều nhập dạng văn bản) | Chuẩn hóa mã thành chữ in hoa, bỏ khoảng trắng hai đầu; thêm đơn vào cuối; in Đã thêm đơn <mã>. Hiện có <n> đơn. | Mã trống: Mã đơn không được để trống; mã trùng: Mã đơn <MÃ> đã tồn tại; người nhận trống: Người nhận không được để trống; quận trống: Quận không được để trống; COD không phải số nguyên không âm: Tiền thu hộ phải là số nguyên không âm. Menu in thêm tiền tố Lỗi: . Danh sách không đổi nếu dữ liệu sai. |
| 3. Tra cứu | Mã đơn cần tìm | Tìm tuần tự từ đầu; nếu thấy, in thông tin đơn và số lần so sánh | Không tìm thấy: Không tìm thấy đơn <mã> (đã so sánh <số lần> mã).; mã tra cứu được bỏ khoảng trắng và không phân biệt hoa thường |
| 4. Đếm theo quận | Tên quận | Đếm không phân biệt hoa thường, bỏ khoảng trắng hai đầu; in Quận <tên> có <k> đơn. | Tên quận trống: Lỗi: Quận không được để trống |
| Menu | Một lựa chọn từ 1 đến 5 | 1–4 gọi chức năng tương ứng; 5 thoát chương trình | abc, 7, 2.5 hoặc Enter: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi hỏi lại |

## 2. Luồng chương trình

1. Gọi make_orders() để lấy bản sao danh sách đơn mẫu.
2. Hiển thị menu và nhận lựa chọn của người dùng.
3. Nếu chọn 1, duyệt danh sách, in từng đơn và tính tổng số đơn, tổng COD.
4. Nếu chọn 2, nhận bốn trường dữ liệu; gọi add_order(). Hàm kiểm tra và chuẩn hóa dữ liệu trước khi thêm. Nếu phát sinh ValueError, in lỗi và giữ nguyên danh sách.
5. Nếu chọn 3, nhận mã, gọi find_order(). Duyệt từ đầu danh sách, tăng biến đếm sau mỗi lần so sánh và dừng khi tìm thấy.
6. Nếu chọn 4, nhận tên quận; nếu tên trống thì báo lỗi, ngược lại gọi count_by_district() để đếm.
7. Nếu chọn 5, in Đã lưu ca làm việc. Tạm biệt! và kết thúc vòng lặp.
8. Với mọi lựa chọn khác, in thông báo không hợp lệ và quay lại menu.

## 3. Số lần so sánh của tra cứu

Tìm kiếm tuần tự so sánh mã cần tìm với mã từng đơn theo thứ tự từ đầu danh sách. Nếu tìm thấy thì dừng ngay; nếu không có thì phải duyệt hết danh sách.

| Trường hợp | Với 5 đơn mẫu | Với n đơn |
|---|---:|---:|
| Mã ở đầu (GH1001) | 1 lần | 1 lần (tốt nhất) |
| Mã ở cuối (GH1005) | 5 lần | n lần |
| Mã không có (GH9999) | 5 lần | n lần |

Vì vậy, trường hợp tốt nhất là 1 phép so sánh, trường hợp xấu nhất là n phép so sánh.

## 4. Big-O thời gian

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách và tổng COD | O(n) | Duyệt n đơn để in và tính tổng. |
| 2. Thêm đơn | O(n) | Cần duyệt danh sách để kiểm tra mã trùng; thao tác thêm cuối danh sách trung bình O(1). |
| 3. Tra cứu đơn | O(n) | Tìm kiếm tuần tự; tốt nhất O(1), xấu nhất O(n). |
| 4. Đếm theo quận | O(n) | Phải kiểm tra quận của toàn bộ n đơn. |

Trong đó n là số đơn hàng hiện có trong danh sách.
