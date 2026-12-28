# CÁC PHƯƠNG PHÁP GIẢM THIỂU LỖI PHẦN MỀM VÀ GIÁM SÁT LỖI VỚI ROLLBAR

## 1. Giới thiệu

Dự án tìm hiểu các phương pháp giảm thiểu lỗi trong quá trình phát triển phần mềm, đồng thời thực hành sử dụng Rollbar để giám sát và theo dõi lỗi phát sinh trong thời gian chạy của ứng dụng.

## 2. Mục tiêu
- Tìm hiểu các loại lỗi thường gặp trong phát triển phần mềm.
- Nghiên cứu nguyên nhân và cách phòng ngừa lỗi.
- Tìm hiểu các kỹ thuật kiểm thử, gỡ lỗi và xử lý ngoại lệ.
- Thực hành tích hợp Rollbar vào ứng dụng.
- Giám sát, ghi nhận và phân tích lỗi trong thời gian chạy.

## 3. Nội dung nghiên cứu

### 3.1. Các phương pháp giảm thiểu lỗi
- Phân tích và xác định yêu cầu.
- Thiết kế phần mềm hạn chế sai sót.
- Kiểm thử phần mềm.
- Rà soát và đánh giá mã nguồn.
- Gỡ lỗi và xử lý ngoại lệ.
- Ghi nhật ký hoạt động của ứng dụng.

### 3.2. Thực hành giám sát lỗi với Rollbar
- Giới thiệu công cụ Rollbar.
- Tạo và cấu hình dự án trên Rollbar.
- Tích hợp Rollbar vào ứng dụng.
- Tạo các tình huống phát sinh lỗi.
- Theo dõi lỗi trên bảng điều khiển Rollbar.
- Phân tích thông tin và khắc phục lỗi.

## 4. Công nghệ và công cụ
- Ngôn ngữ lập trình: Python.
- Công cụ giám sát lỗi: Rollbar.
- Công cụ quản lý mã nguồn: Git và GitHub.

## 5. Kết quả mong đợi

- Hiểu được các phương pháp giảm thiểu lỗi phần mềm.
- Biết cách phát hiện và xử lý lỗi trong ứng dụng.
- Tích hợp thành công Rollbar.
- Theo dõi và phân tích được lỗi phát sinh trong thời gian chạy.
- Nâng cao độ tin cậy và chất lượng phần mềm.

## 6. Tác giả

Thực hiện trong khuôn khổ bài học và thực hành về kiểm thử, đảm bảo chất lượng phần mềm.

## 7. Chạy kiểm tra các checkpoint

Các kiểm tra CP1-CP4 được đặt tại `tests/kiem_thu_loi.py`. Chạy từ thư mục gốc repository:

```bash
python3 -m unittest discover -s tests -p "kiem_thu_loi.py"
```

Kiểm tra sẽ báo rõ checkpoint và tệp cần bổ sung khi điều kiện chưa đạt. Một số nội dung
cần chạy ứng dụng hoặc xác minh trên Rollbar Dashboard được ghi thành checklist thủ công
trong `checkpoint.md`; kiểm tra tự động không thay thế các bước đó. Khi hoàn tất các
checkpoint, chạy lại đúng lệnh trên để kiểm tra tổng thể.
