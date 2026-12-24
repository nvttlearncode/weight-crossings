# Weight Crossings

Khi hai nhóm chấm cùng phương án nhưng ưu tiên khác nhau, phương án nào dẫn đầu ở từng mức thỏa hiệp? Công cụ tìm cả phương án chỉ thắng ở giữa hoặc chỉ đồng hạng tại đúng một điểm.

## Cài và chạy

Cài Python 3.10+ rồi mở terminal tại thư mục dự án. Chỉ dùng [thư viện chuẩn Python](https://docs.python.org/3/library/), không cần cài gói.

```sh
python3 crossings.py example.csv
python3 -m unittest -v
```

Trên Windows, nếu không có lệnh `python3`, hãy dùng `python`.

CSV UTF-8 có cột đầu là `option`, tiếp theo là ít nhất hai tiêu chí. Hai hàng `start` và `end` chứa trọng số không âm, tổng mỗi hàng dương. Các hàng còn lại là tên duy nhất và điểm số cùng thang đo, cao hơn là tốt hơn. Dùng số nguyên, thập phân hoặc phân số. Mẫu tự tạo minh họa lựa chọn tuyến đi.

Mỗi bộ trọng số được chuẩn hóa riêng về tổng 1. Với t từ 0 đến 1, dùng (1−t) × start + t × end. Ví dụ, Balanced đứng đầu trong [3/10, 7/10], đồng hạng với Express ở biên trái và Budget ở biên phải. Khoảng đóng có thể chồng nhau. Phương án vắng mặt không bao giờ đứng đầu.

## Khác biệt và giới hạn

[Decision Matrix Builder](https://github.com/dave1010/tools/tree/main/tools/decision-matrix-builder) cập nhật tổng điểm khi sửa bảng. [ARQS](https://www.arqs.ca/software/decision-matrix) khảo sát độ nhạy từng trọng số và thử nhiều biến thể. Weight Crossings giao các bất đẳng thức tuyến tính từng cặp bằng phân số để tìm chính xác toàn bộ khoảng dẫn đầu giữa hai chính sách.

Chỉ xét đoạn nối hai chính sách và tổng điểm tuyến tính. Chi phí so sánh tăng theo bình phương số phương án. Người dùng cần tự đổi chiều tiêu chí như chi phí trước khi nhập.

Giấy phép MIT.
