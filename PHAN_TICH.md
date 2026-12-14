# Phân tích và thiết kế: lịch hẹn Vinmec

## 1. Input / Output

| Chức năng                  | Dữ liệu nhập (kiểu)              | Kết quả in ra khi hợp lệ                                                      | Thông báo trong các bẫy                                                  |
| -------------------------- | -------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| 1.Đặt lịch                 | Tên bệnh nhân (String)           | Đã đặt VMxxx cho <tên>.                                                       | Lỗi: Tên bệnh nhân không được để trống                                   |
| 2.Hủy lịch                 | Mã lịch hẹn (String)             | Đã hủy <MÃ>.                                                                  | Lỗi: Không tìm thấy lịch hẹn; Lỗi: Lịch hẹn đã hủy trước đó              |
| 3.Dọn lịch đã hủy          | Chọn giải pháp 1 hoặc 2 (String) | Đã dọn <k> lịch hủy. Còn <m> lịch hẹn.                                        | Lựa chọn ngoài 1, 2 in Lựa chọn không hợp lệ.                            |
| 4.Xem lịch hẹn             | Không có                         | Từng dòng <mã> \| <tên> \| <trạng thái>                                       | Danh sách rỗng in Chưa có lịch hẹn nào.                                  |
| 5.Đo so sánh hai giải pháp | Không có                         | Bảng n \| giải pháp 1 (ms) \| giải pháp 2 (ms) với n = 10.000, 20.000, 40.000 | Không có                                                                 |
| 6.Thoát                    | Không có                         | Đã đóng sổ lịch hẹn. Tạm biệt!                                                | Lựa chọn menu sai in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu appointments = make_appointments().
2. Tạo vòng lặp while True, gọi show_menu() và đọc lựa chọn 1-6:
- 1.Đặt lịch -> nhập tên bệnh nhân -> gọi book(appointments, name) trong try/except ValueError -> in mã mới hoặc Lỗi: <thông báo>.
- 2.Hủy lịch -> nhập mã lịch hẹn -> gọi cancel(appointments, code) trong try/except ValueError -> in Đã hủy <MÃ>. hoặc Lỗi: <thông báo>.
- 3.Dọn lịch đã hủy -> nhập 1 hoặc 2 -> gọi clean_v1 hoặc clean_v2 -> in số lịch đã dọn và số lịch còn lại (sai lựa chọn in Lựa chọn không hợp lệ.).
- 4.Xem lịch hẹn -> nếu rỗng in Chưa có lịch hẹn nào., ngược lại duyệt in từng lịch hẹn.
- 5.Đo so sánh hai giải pháp -> gọi benchmark(SIZES) -> in bảng kết quả ms.
- 6.Thoát -> in Đã đóng sổ lịch hẹn. Tạm biệt! -> break dừng vòng lặp.
- Lựa chọn khác 1-6 -> in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.

## 3. Hai giải pháp

### Giải pháp 1
- Ý tưởng: Duyệt từ đầu đến cuối bằng chỉ số i (vòng while): nếu appointments[i][2] == "đã hủy" thì gọi appointments.pop(i) để xóa trực tiếp và tăng bộ đếm, ngược lại tăng i lên 1.
- Minh họa trên 6 lịch mẫu [VM001, VM002(hủy), VM003(hủy), VM004, VM005(hủy), VM006]: xóa VM002 (dời 4) -> xóa VM003 (dời 3) -> xóa VM005 (dời 1) -> còn [VM001, VM004, VM006].
- Mã giả:
  removed = 0; i = 0
  khi i < len(appointments): nếu hủy thì pop(i) và removed += 1, ngược lại i += 1
- Số lần dời phần tử: trên 6 lịch mẫu dời 4 + 3 + 1 = 8 lần; với n lịch (k lịch hủy) tốn tối đa O(k * n) bước, trường hợp xấu nhất O(n^2); bộ nhớ phụ O(1).

### Giải pháp 2
- Ý tưởng: Dùng hai con trỏ ngay trên list: biến write đánh dấu vị trí ghi tiếp theo; duyệt i từ 0 đến hết list, phần tử nào khác "đã hủy" thì ghi đè vào appointments[write] và tăng write lên 1; cuối cùng cắt bỏ phần dư bằng del appointments[write:].
- Minh họa trên 6 lịch mẫu: giữ VM001 ở ô 0 -> bỏ VM002, VM003 -> dời VM004 sang ô 1 -> bỏ VM005 -> dời VM006 sang ô 2 -> cắt bỏ 3 ô cuối -> còn [VM001, VM004, VM006].
- Mã giả:
  write = 0
  với i từ 0 đến n - 1: nếu không hủy thì gán appointments[write] = appointments[i] và write += 1
  cắt bỏ appointments[write:]
- Số lần dời phần tử: trên 6 lịch mẫu dời 2 lần (VM004 và VM006, hoặc 3 lần ghi nếu tính cả VM001); với n lịch luôn duyệt đúng n bước nên thời gian O(n), bộ nhớ phụ O(1).

## 4. So sánh

| Tiêu chí                   | Giải pháp 1                                       | Giải pháp 2                                     |
| -------------------------- | ------------------------------------------------- | ----------------------------------------------- |
| Tốc độ (Big-O, số đo)      | O(n^2) (63.01 ms ở n = 40.000)                    | O(n) (6.02 ms ở n = 40.000)                     |
| Bộ nhớ phụ                 | O(1)                                              | O(1)                                            |
| Độ dễ đọc                  | Ngắn nhưng dễ nhầm chỉ số khi xóa trong lúc duyệt | Rõ ràng theo mẫu hai con trỏ                    |
| Dễ bảo trì                 | Tách biệt rõ điều kiện xóa                        | Dễ mở rộng điều kiện lọc, không lỗi lệch chỉ số |
| Phù hợp cụm phòng khám lớn | Không phù hợp (200.000 lịch bị treo)              | Rất phù hợp (200.000 lịch chạy dưới 1 giây)     |

Phiên bản Python, máy đo: Python 3.14.5, macOS (Darwin x86_64).

| n      | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ------ | ---------------- | ---------------- |
| 10.000 | 4.27             | 1.46             |
| 20.000 | 15.86            | 3.00             |
| 40.000 | 63.01            | 6.02             |

Lựa chọn và lý do: Chọn Giải pháp 2 (hai con trỏ ghi đè tại chỗ) vì đạt độ phức tạp O(n) và bộ nhớ phụ O(1), thời gian tăng tuyến tính khi n gấp đôi (1.46 -> 3.00 -> 6.02 ms), đáp ứng yêu cầu dọn 200.000 lịch dưới 1 giây mà không làm thay đổi tham chiếu list gốc.
