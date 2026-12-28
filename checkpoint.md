# CHECKPOINT – QUẢN LÝ LỖI PHẦN MỀM VỚI ROLLBAR

**Ngày cập nhật:** 28/12/2026  
**Kho mã nguồn:** https://github.com/TuNGuyen-037/GM_Software-error-management-rollbar  
**Nhánh chính:** `main`

---

## 1. Mục tiêu dự án

Nghiên cứu các phương pháp phòng ngừa, phát hiện và giảm thiểu lỗi trong quá trình phát triển phần mềm; thực hành tích hợp Rollbar để ghi nhận, giám sát và phân tích lỗi phát sinh khi ứng dụng đang chạy.

## 2. Trạng thái repository đã xác minh

Repository GitHub đang ở trạng thái công khai. Trang repository hiển thị nhánh `main` và có 3 commit tại thời điểm kiểm tra.

Cấu trúc cấp cao đang hiển thị:

```text
GM_Software-error-management-rollbar/
├── docs/
├── src/
├── tests/
├── README.md
└── requirements.txt
```

README hiện đã giới thiệu:
- Mục tiêu tìm hiểu các loại lỗi và nguyên nhân gây lỗi.
- Các phương pháp giảm thiểu lỗi: phân tích yêu cầu, thiết kế hạn chế sai sót, kiểm thử, rà soát mã nguồn, gỡ lỗi, xử lý ngoại lệ và ghi nhật ký.
- Phần thực hành Rollbar: cấu hình dự án, tích hợp ứng dụng, tạo tình huống lỗi, theo dõi trên bảng điều khiển và phân tích/khắc phục lỗi.
- Công nghệ dự kiến: Python, Rollbar, Git và GitHub.

**Lưu ý về mức độ xác minh:** Trong lần kiểm tra này, trang GitHub cho phép xác nhận cấu trúc thư mục và nội dung README, nhưng không tải/đọc được nội dung bên trong `docs/`, `src/` và `tests/`. Vì vậy, checkpoint không khẳng định các chức năng thực hành đã được triển khai hoặc kiểm thử thành công.

Ngoài ra, trang `requirements.txt` hiện hiển thị 0 dòng (0 byte). Cần kiểm tra lại tệp này trong repository và bổ sung các thư viện cần thiết nếu dự án sử dụng Python.

## 3. Nội dung đã có

- [x] Tạo repository GitHub công khai.
- [x] Có README giới thiệu mục tiêu, nội dung nghiên cứu và công nghệ.
- [x] Có các thư mục `docs/`, `src/` và `tests/`.
- [ ] Chưa xác minh được nội dung tài liệu trong `docs/`.
- [ ] Chưa xác minh được mã nguồn ứng dụng trong `src/`.
- [ ] Chưa xác minh được các ca kiểm thử trong `tests/`.
- [ ] Chưa xác minh việc tích hợp và gửi lỗi lên Rollbar.
- [ ] Chưa xác minh kết quả hiển thị trên Rollbar Dashboard.

## 4. Công việc tiếp theo

### Giai đoạn 1 – Hoàn thiện phần lý thuyết

- [ ] Trình bày khái niệm lỗi phần mềm, lỗi thời gian chạy và nguyên nhân thường gặp.
- [ ] Phân loại lỗi: lỗi cú pháp, lỗi khi thực thi, lỗi logic và lỗi dữ liệu/đầu vào.
- [ ] Trình bày các biện pháp phòng ngừa: xác định yêu cầu, thiết kế, quy ước lập trình và rà soát mã nguồn.
- [ ] Trình bày kiểm thử, gỡ lỗi, xử lý ngoại lệ và ghi nhật ký.
- [ ] Bổ sung tài liệu tham khảo.

### Giai đoạn 2 – Xây dựng ứng dụng minh họa

- [ ] Xây dựng một ứng dụng Python nhỏ để minh họa các tình huống lỗi.
- [ ] Tạo các tình huống có kiểm soát, ví dụ: chia cho 0, truy cập khóa không tồn tại, dữ liệu đầu vào không hợp lệ và lỗi phát sinh khi xử lý.
- [ ] Bổ sung xử lý ngoại lệ phù hợp để ứng dụng không dừng ngoài dự kiến.
- [ ] Tách mã nguồn ứng dụng và các ví dụ lỗi để dễ theo dõi.

### Giai đoạn 3 – Tích hợp Rollbar

- [ ] Tạo dự án trên Rollbar và lấy mã truy cập dành cho môi trường phù hợp.
- [ ] Lưu mã truy cập bằng biến môi trường, không ghi trực tiếp vào mã nguồn.
- [ ] Cài đặt thư viện Rollbar và cập nhật `requirements.txt`.
- [ ] Khởi tạo Rollbar trong ứng dụng Python.
- [ ] Gửi thử một thông báo và một ngoại lệ có chủ đích lên Rollbar.
- [ ] Kiểm tra sự kiện, thông tin lỗi và dấu vết ngăn xếp trên Dashboard.
- [ ] Chụp ảnh minh chứng quá trình giám sát.

### Giai đoạn 4 – Kiểm thử và đánh giá

- [ ] Viết kiểm thử cho các chức năng và tình huống lỗi.
- [ ] Chạy kiểm thử và ghi lại kết quả.
- [ ] Đối chiếu lỗi trước và sau khi áp dụng biện pháp xử lý.
- [ ] Đánh giá khả năng phát hiện, theo dõi và hỗ trợ khắc phục lỗi của Rollbar.
- [ ] Cập nhật README với hướng dẫn cài đặt và chạy dự án.

## 5. Cấu trúc thư mục mục tiêu

Có thể điều chỉnh cấu trúc hiện tại theo hướng sau:

```text
GM_Software-error-management-rollbar/
├── docs/
│   ├── tong-quan-loi-phan-mem.md
│   ├── phuong-phap-giam-thieu-loi.md
│   └── huong-dan-rollbar.md
├── src/
│   ├── main.py
│   ├── error_examples.py
│   └── rollbar_config.py
├── tests/
│   └── test_errors.py
├── screenshots/
│   └── rollbar-dashboard.png
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── checkpoint.md
```

Đây là cấu trúc mục tiêu tham khảo, không phải xác nhận rằng tất cả tệp trên đã tồn tại.

## 6. Lưu ý bảo mật

- Không đưa mã truy cập Rollbar, mật khẩu hoặc thông tin bí mật vào Git.
- Thêm `.env` vào `.gitignore`.
- Chỉ đưa tên biến môi trường mẫu vào `.env.example`, không đưa giá trị thật.
- Nếu mã truy cập đã từng được commit công khai, cần thu hồi hoặc tạo lại mã truy cập đó.

## 7. Cách tiếp tục công việc

Khi tiếp tục dự án, hãy đọc checkpoint này cùng với README và mã nguồn hiện tại. Ưu tiên kiểm tra nội dung thật trong `docs/`, `src/`, `tests/` và `requirements.txt` trước khi đánh dấu các đầu việc là hoàn thành.

**Trạng thái tổng quát:** Đã có repository và phần giới thiệu dự án; các phần triển khai ứng dụng, tích hợp Rollbar và kiểm thử cần được kiểm tra, hoàn thiện và ghi nhận bằng kết quả thực tế.

## 8. Bộ kiểm tra CP1-CP4

Các kiểm tra chấp nhận tự động nằm trong `tests/kiem_thu_loi.py`. Chạy từ thư mục gốc
repository:

```bash
python3 -m unittest discover -s tests -p "kiem_thu_loi.py"
```

Khi một điều kiện chưa đạt, kết quả kiểm thử nêu CP và tệp cần sửa. Các kiểm tra này
xác nhận nội dung tài liệu bắt buộc, cú pháp Python, một số điều kiện cấu hình Rollbar
và hướng dẫn chạy kiểm thử; chúng **không** xác nhận ứng dụng hoạt động đúng hoặc sự
kiện đã xuất hiện trên Rollbar. Hoàn tất các CP rồi chạy lại lệnh trên để kiểm tra tổng
thể.

| Checkpoint | Điều kiện cần kiểm tra | Tệp cần sửa nếu chưa đạt |
|---|---|---|
| CP1 – Lý thuyết | Tài liệu giảm thiểu lỗi có phân tích, thiết kế, kiểm thử, rà soát, xử lý ngoại lệ, ghi nhật ký và tài liệu tham khảo. Tài liệu gỡ lỗi có phân loại lỗi và kỹ thuật gỡ lỗi. | `docs/cac-phuong-phap-giam-thieu-loi.md`, `docs/ky-thuat-go-loi.md` |
| CP2 – Ứng dụng minh họa | Các tệp mã nguồn tồn tại, không rỗng và đúng cú pháp Python. Sau khi có ứng dụng, chạy thủ công từng tình huống lỗi và xác nhận ngoại lệ được xử lý theo thiết kế. | `src/ung_dung.py`, `src/vi_du_loi.py`; bổ sung kiểm thử hành vi tại `tests/kiem_thu_loi.py` khi đã xác định giao diện ứng dụng |
| CP3 – Rollbar | Có dependency Rollbar, khởi tạo client từ biến môi trường, có `.env.example`, `.env` được Git bỏ qua và không commit token thật. | `requirements.txt`, `src/ung_dung.py` hoặc tệp cấu hình trong `src/`, `.env.example`, `.gitignore` |
| CP4 – Kiểm thử/đánh giá | Có hướng dẫn chạy bộ kiểm thử; chạy toàn bộ kiểm tra tự động và lưu kết quả. Xác minh gửi thông báo/ngoại lệ, Dashboard và ảnh minh chứng thủ công. | `tests/kiem_thu_loi.py`, `README.md`, `docs/huong-dan-rollbar.md`, `results/`, `images/` |

### Kiểm tra thủ công bắt buộc

- **CP2:** Chạy từng ví dụ chia cho 0, truy cập khóa không tồn tại và đầu vào không hợp lệ.
  Xác nhận từng trường hợp được kích hoạt có chủ đích, thông báo/ngoại lệ đúng mong đợi
  và ứng dụng không dừng ngoài dự kiến. Ghi rõ lệnh chạy và kết quả tại `results/`.
- **CP3:** Với token được cấp qua biến môi trường (không đưa token vào lệnh, log hoặc
  repository), gửi một thông báo và một ngoại lệ thử nghiệm. Mở Rollbar Dashboard để
  xác nhận cả hai sự kiện, nội dung và stack trace; lưu ảnh đã loại bỏ thông tin nhạy cảm
  tại `images/` và ghi kết quả tại `results/`.
- **CP4:** Sau khi các mục CP1-CP3 hoàn tất, chạy lại lệnh kiểm thử ở đầu mục này. Chỉ
  đánh dấu hoàn thành khi lệnh thoát với mã 0, các bước thủ công nêu trên đạt, và kết quả
  thực tế được lưu lại. Không đánh dấu CP hoàn tất chỉ dựa trên việc tệp đã tồn tại.

Hiện bộ kiểm tra chỉ đánh giá điều kiện tĩnh có thể xác minh an toàn trong repository.
Kiểm thử hành vi ứng dụng và xác nhận Rollbar cần được thực hiện khi mã ứng dụng/cấu hình
đã có; không gửi token hoặc sự kiện thử nghiệm tự động trong bộ kiểm tra này.
