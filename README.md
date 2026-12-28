# Hoàn thiện bài tập: Giảm thiểu lỗi phần mềm và giám sát với Rollbar

README này là lộ trình để hoàn thiện bài theo từng checkpoint. Làm lần lượt từ **CP1
đến CP4**, cập nhật đúng tệp được nêu và chỉ đánh dấu hoàn thành khi có kết quả kiểm
tra hoặc minh chứng thực tế. Danh sách kiểm tra chi tiết cũng có trong
[`checkpoint.md`](./checkpoint.md).

## Mục tiêu bài tập

1. Tìm hiểu các loại lỗi phần mềm và cách phòng ngừa, phát hiện, xử lý lỗi.
2. Tạo ứng dụng Python nhỏ có một số tình huống lỗi được kiểm soát.
3. Tích hợp Rollbar để ghi nhận lỗi khi ứng dụng chạy.
4. Kiểm tra ứng dụng, đánh giá kết quả và lưu minh chứng.

## Trước khi bắt đầu

- Cài Python 3 và Git.
- Mở terminal tại thư mục gốc của repository.
- Chạy `python3 --version` để kiểm tra Python. Trên Windows, có thể dùng `python --version`
  và thay `python3` trong các lệnh bên dưới bằng `python`.
- Đọc [`checkpoint.md`](./checkpoint.md) để biết tiêu chí chi tiết. Các tệp `docs/`,
  `src/` và `requirements.txt` hiện có thể còn rỗng; đây là những phần cần hoàn thiện.
- Các kiểm tra trong `tests/kiem_thu_loi.py` dùng thư viện có sẵn của Python, chưa cần
  cài thêm gói để chạy chúng.

Chạy kiểm tra hiện trạng:

```bash
python3 -m unittest discover -s tests -p "kiem_thu_loi.py"
```

Khi còn checkpoint chưa làm, kiểm tra có thể báo lỗi. Đọc phần thông báo sau `CP1`,
`CP2` hoặc `CP3`: thông báo sẽ chỉ ra tệp cần bổ sung. Mục tiêu cuối cùng là hoàn thành
các bước bên dưới rồi chạy lại để toàn bộ kiểm tra tự động đạt.

## CP1 – Viết phần lý thuyết

### Bước 1: Trình bày cách giảm thiểu lỗi

Sửa [`docs/cac-phuong-phap-giam-thieu-loi.md`](./docs/cac-phuong-phap-giam-thieu-loi.md).
Viết bằng lời của mình, có giải thích và ví dụ ngắn cho các chủ đề:

- Phân tích yêu cầu và thiết kế phần mềm.
- Kiểm thử và rà soát mã nguồn.
- Xử lý ngoại lệ và ghi nhật ký.
- Tài liệu tham khảo ở cuối bài.

### Bước 2: Trình bày loại lỗi và cách gỡ lỗi

Sửa [`docs/ky-thuat-go-loi.md`](./docs/ky-thuat-go-loi.md). Nêu khái niệm/nguyên nhân
và ví dụ cho lỗi cú pháp, lỗi khi thực thi, lỗi logic và lỗi dữ liệu đầu vào. Sau đó
giải thích cách tái hiện lỗi, đọc thông báo lỗi/stack trace, tìm nguyên nhân và xác nhận
đã sửa.

### Bước 3: Kiểm tra CP1

Chạy lại lệnh kiểm thử ở trên. CP1 tự động kiểm tra các chủ đề bắt buộc trong hai tài
liệu. Đọc lại tài liệu để bảo đảm nội dung có giải thích, không chỉ có từ khóa.

**Hoàn tất CP1 khi:** cả hai tài liệu có nội dung, đủ các chủ đề trên và đã có tài liệu
tham khảo.

## CP2 – Làm ứng dụng minh họa lỗi

### Bước 1: Tạo ứng dụng và ví dụ lỗi

- Sửa [`src/ung_dung.py`](./src/ung_dung.py) để làm điểm chạy ứng dụng và điều phối
  các ví dụ.
- Sửa [`src/vi_du_loi.py`](./src/vi_du_loi.py) để tách riêng các ví dụ: chia cho 0,
  truy cập khóa không tồn tại và đầu vào không hợp lệ.
- Với từng tình huống, xác định trước đầu vào, kết quả mong đợi và cách xử lý. Chỉ kích
  hoạt lỗi có chủ đích khi người chạy chọn tình huống đó; không để lỗi làm ứng dụng
  dừng ngoài dự kiến.

### Bước 2: Kiểm tra CP2

Chạy bộ kiểm tra tự động. CP2 hiện kiểm tra các tệp mã nguồn không rỗng và cú pháp
Python hợp lệ; **điều này chưa chứng minh hành vi ứng dụng đúng**.

Chạy ứng dụng theo hướng dẫn mà em viết trong mã/README, lần lượt thử từng tình huống.
Ghi lại đầu vào, kết quả mong đợi và kết quả thực tế. Sau khi xác định được cách gọi
các chức năng của ứng dụng, bổ sung kiểm thử hành vi vào
[`tests/kiem_thu_loi.py`](./tests/kiem_thu_loi.py).

**Hoàn tất CP2 khi:** từng tình huống đã chạy được, kết quả đúng mong đợi, lỗi được xử
lý phù hợp và có kết quả kiểm thử được ghi lại.

## CP3 – Tích hợp Rollbar an toàn

### Bước 1: Chuẩn bị cấu hình

- Tạo project trên Rollbar và lấy access token phù hợp cho môi trường thử nghiệm.
- Thêm thư viện `rollbar` vào [`requirements.txt`](./requirements.txt), rồi cài các
  dependency bằng `python3 -m pip install -r requirements.txt`.
- Khởi tạo Rollbar trong `src/ung_dung.py` hoặc một tệp cấu hình trong `src/`. Đọc
  token từ biến môi trường `ROLLBAR_ACCESS_TOKEN`; không viết giá trị token trực tiếp
  vào mã nguồn.
- Tạo `.env.example` chỉ ghi tên biến, ví dụ `ROLLBAR_ACCESS_TOKEN=` (để trống, không
  điền token thật).
- Tạo hoặc cập nhật `.gitignore` để bỏ qua `.env`, nhưng vẫn giữ `.env.example` trong
  repository.

Khi chạy thử, đặt token trong biến môi trường của terminal thay vì ghi vào lệnh, mã
nguồn, README, ảnh chụp hoặc log. Ví dụ:

```bash
export ROLLBAR_ACCESS_TOKEN="token-cua-moi-truong-thu-nghiem"
```

Trên PowerShell:

```powershell
$env:ROLLBAR_ACCESS_TOKEN = "token-cua-moi-truong-thu-nghiem"
```

Không commit token thật. Nếu token đã từng bị đưa lên GitHub, hãy thu hồi token đó trên
Rollbar và tạo token mới.

### Bước 2: Kiểm tra CP3

Chạy bộ kiểm tra tự động để kiểm tra dependency, cấu hình môi trường, tệp mẫu và
`.gitignore`. Sau đó, khi có cấu hình và token thử nghiệm, chạy ứng dụng và gửi một
thông báo cùng một ngoại lệ có chủ đích.

Mở Rollbar Dashboard để xác nhận hai sự kiện đã xuất hiện, kiểm tra nội dung và stack
trace. Bước gửi sự kiện **không** được chạy tự động bởi bộ kiểm thử repository.

**Hoàn tất CP3 khi:** cấu hình lấy token từ môi trường, không lộ token trong Git và
Dashboard nhận được sự kiện thử nghiệm như dự kiến.

## CP4 – Kiểm thử tổng thể và hoàn thiện báo cáo

### Bước 1: Kiểm thử ứng dụng

Chạy lại từng tình huống CP2 và xác nhận ứng dụng xử lý đúng. Nếu có sửa ứng dụng, chạy
lại các kiểm thử hành vi đã viết. Không chỉ dựa vào việc chương trình chạy mà cần so
sánh kết quả thực tế với kết quả mong đợi.

### Bước 2: Chạy toàn bộ kiểm tra tự động

Từ thư mục gốc repository, chạy:

```bash
python3 -m unittest discover -s tests -p "kiem_thu_loi.py"
```

Chỉ xem phần kiểm tra tự động là đạt khi lệnh kết thúc với `OK` và mã thoát bằng 0.
Nếu có lỗi, đọc thông báo để biết CP/tệp cần sửa, sửa đúng tệp đó rồi chạy lại.

### Bước 3: Ghi kết quả và minh chứng

- Ghi lệnh chạy, đầu vào, kết quả mong đợi, kết quả thực tế và đạt/không đạt trong
  thư mục [`results/`](./results/).
- Lưu ảnh Rollbar Dashboard đã che thông tin nhạy cảm trong [`images/`](./images/).
- Hoàn thiện [`docs/huong-dan-rollbar.md`](./docs/huong-dan-rollbar.md) với các bước
  cấu hình và cách xem sự kiện.
- Cập nhật các mục trong [`checkpoint.md`](./checkpoint.md) dựa trên kết quả thực tế.

### Bước 4: Rà soát lần cuối

- Chạy lại bộ kiểm tra tự động sau mọi thay đổi.
- Xác nhận không có token hoặc dữ liệu bí mật trong các tệp đã thay đổi.
- Kiểm tra hướng dẫn cài đặt/chạy ứng dụng và tài liệu có khớp với kết quả đã làm.
- Chỉ đánh dấu hoàn thành những mục đã kiểm thử hoặc có minh chứng.

## Các tệp chính cần hoàn thiện

| Tệp | Nội dung cần làm |
|---|---|
| [`docs/cac-phuong-phap-giam-thieu-loi.md`](./docs/cac-phuong-phap-giam-thieu-loi.md) | Phương pháp giảm thiểu lỗi, ví dụ, tài liệu tham khảo |
| [`docs/ky-thuat-go-loi.md`](./docs/ky-thuat-go-loi.md) | Phân loại lỗi và các bước gỡ lỗi |
| [`src/ung_dung.py`](./src/ung_dung.py) | Ứng dụng minh họa và khởi tạo Rollbar |
| [`src/vi_du_loi.py`](./src/vi_du_loi.py) | Các tình huống lỗi có kiểm soát |
| [`requirements.txt`](./requirements.txt) | Thư viện cần thiết, gồm Rollbar khi tích hợp |
| [`.env.example`](./.env.example) và [`.gitignore`](./.gitignore) | Tên biến mẫu và loại trừ cấu hình bí mật |
| [`tests/kiem_thu_loi.py`](./tests/kiem_thu_loi.py) | Kiểm tra điều kiện checkpoint và kiểm thử hành vi ứng dụng |
| [`docs/huong-dan-rollbar.md`](./docs/huong-dan-rollbar.md) | Hướng dẫn cấu hình, gửi thử và xem sự kiện |
| [`results/`](./results) và [`images/`](./images) | Kết quả kiểm thử và ảnh minh chứng đã che thông tin nhạy cảm |

## Giới hạn của bộ kiểm tra hiện tại

[`tests/kiem_thu_loi.py`](./tests/kiem_thu_loi.py) kiểm tra nội dung tài liệu bắt buộc,
cú pháp Python, một số dấu hiệu cấu hình Rollbar/bảo mật và hướng dẫn chạy kiểm thử.
Nó không tự xác nhận logic ứng dụng, không kết nối Rollbar và không xác nhận Dashboard.
Các phần đó phải được chạy/xem thủ công và ghi kết quả theo CP2-CP4.
