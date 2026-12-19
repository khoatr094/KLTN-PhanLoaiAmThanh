# KLTN-PhanLoaiAmThanh

Ứng dụng nhận diện từ một đến ba nhãn trong bảy lớp âm thanh bằng CNN4,
ResCNN và BEATs: còi xe, trẻ em vui chơi, chó sủa, tiếng súng, búa khoan,
còi hú và nhạc đường phố. BEATs có bộ cảnh báo âm ngoài bảy lớp riêng.

![Ảnh giao diện](docs/assets/demo.png)

## 1. Tải bản đầy đủ để chạy dễ nhất

Vào **Releases** của repo, tải **KLTN-PhanLoaiAmThanh.zip** rồi giải nén.
Bản đầy đủ đi kèm năm tệp trọng số đã kiểm tra trong thư mục `models/`.
Khi bản phát hành chưa có trên GitHub, người bàn giao phải cung cấp ZIP này trực tiếp;
nút **Code → Download ZIP** chỉ tải mã nguồn, không kèm trọng số lớn.

Không cần tải UrbanSound8K, ESC-50 hay dữ liệu huấn luyện để chạy nhận diện.
Chỉ cần thư viện và năm tệp trọng số đúng phiên bản. Không cần mở notebook Kaggle.
Internet cần cho lần cài thư viện; bản đầy đủ không cần tải trọng số khi mở ứng dụng.

## 2. Chuẩn bị Python

Môi trường đã kiểm tra: **Python 3.13**, PyTorch 2.7.1, Gradio 5.50.0.
Các phiên bản thư viện nằm trong `requirements.txt`. Chưa xác nhận mọi hệ điều hành/CUDA.

Trên Windows, cài Python 3.13 từ python.org và chọn **Add Python to PATH**.
Mở PowerShell, kiểm tra:

```powershell
python --version
```

Nếu máy có nhiều bản Python, dùng `py -3.13` thay cho `python` ở bước tạo môi trường.
Có thể chạy trên CPU, không bắt buộc có NVIDIA GPU. BEATs có thể mất thời gian nạp.

## 3. Cài thư viện lần đầu — Windows

Mở thư mục đã giải nén, nơi có `app.py`, `requirements.txt` và `models/`.
Bấm thanh địa chỉ Explorer, gõ `powershell`, nhấn Enter.
Chạy từng dòng, đợi dòng trước kết thúc thành công rồi chạy dòng tiếp theo:

```powershell
# Tạo môi trường riêng, chỉ cần làm một lần
python -m venv .venv

# Cài thư viện
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# Xác nhận code và năm tệp trọng số đều hợp lệ
.\.venv\Scripts\python.exe tools\check_package.py --with-models

# Khởi động và tự mở trình duyệt
.\.venv\Scripts\python.exe app.py
```

Khi thấy thông báo kiểm tra thành công và ứng dụng sẵn sàng,
trình duyệt sẽ mở địa chỉ cục bộ, thường là **http://127.0.0.1:7870**.
Không đóng cửa sổ PowerShell trong khi dùng ứng dụng.

## 4. Các lần sử dụng sau

Nhấp đúp **CHAY_UNG_DUNG.bat**, hoặc chạy tại thư mục ứng dụng:

```powershell
.\.venv\Scripts\python.exe app.py
```

Nếu không tự mở trình duyệt, mở địa chỉ được in trong cửa sổ lệnh.
Dừng ứng dụng bằng **Ctrl+C** trong cửa sổ lệnh.

## 5. Khi chỉ tải mã nguồn và chưa có trọng số

Ưu tiên tải bản đầy đủ ở mục 1. Nếu đã có `TRONG_SO_UNG_DUNG.zip`,
chép ZIP cạnh `app.py`, không cần tự đổi tên các checkpoint, rồi chạy:

```powershell
.\.venv\Scripts\python.exe tools\prepare_models.py --zip ".\TRONG_SO_UNG_DUNG.zip"
.\.venv\Scripts\python.exe tools\check_package.py --with-models
.\.venv\Scripts\python.exe app.py
```

Nguồn tải bổ sung: [tài nguyên ứng dụng trên Kaggle](https://www.kaggle.com/datasets/f8kinwd/ma-nguon-ung-dung).
Nếu gói Kaggle cung cấp trực tiếp thư mục `models/`, chép thư mục đó cạnh `app.py`
và chạy bước kiểm tra. Không thay checkpoint cuối bằng trọng số BEATs tiền huấn luyện gốc.

Ứng dụng cũng có bộ tải tự động cho gói trọng số trên GitHub Releases.
Chức năng này chỉ được bật trong `configs/model_download.json` sau khi người duy trì
đã phát hành và xác minh đường tải; bản chuẩn bị chưa phát hành sẽ báo hướng dẫn rõ ràng.
Mọi tệp tải về phải khớp kích thước và SHA-256 trong manifest trước khi được dùng.

## 6. Linux/macOS

Tại thư mục ứng dụng, dùng Python 3.13:

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python tools/check_package.py --with-models
.venv/bin/python app.py --no-browser
```

Sau đó mở địa chỉ được in trong terminal. Lệnh trên giả định đã tải bản đầy đủ.
Khả năng cài thư viện và backend âm thanh cần được xác nhận trên máy thực tế.

## 7. Cách sử dụng

1. Chọn một hoặc nhiều mô hình.
2. Tải âm hoặc thu âm; có thể phối trộn tối đa ba nguồn theo giao diện.
3. Giữ chế độ **Tự động** khi muốn mô hình tự dự đoán số nhãn.
4. Bấm phân tích, đợi kết quả tên lớp, điểm mô hình và cảnh báo OOD nếu có.

Chế độ biết trước số lớp phục vụ đối chiếu thủ công, không tạo bảng kết quả chính.
Không suy nhãn từ tên tệp hoặc số file trộn. Điểm hiển thị không bảo đảm xác suất đúng.
Đầu vào tối đa 900 giây, chuyển mono 16 kHz, xử lý cửa sổ 4 giây; thiếu thì đệm 0.
Lịch sử được lưu vào SQLite; `cache/` và `outputs/ood_app/` sinh ra khi dùng,
không đưa dữ liệu người dùng vào Git.

## 8. Lỗi thường gặp

| Thông báo / hiện tượng | Cách xử lý |
|---|---|
| Không tìm thấy `python` | Cài Python 3.13 và bật PATH, hoặc dùng `py -3.13`. |
| Không tìm thấy `requirements.txt` | Mở PowerShell tại thư mục có `app.py`, không ở thư mục cha hoặc bên trong `src`. |
| Không có `.venv\Scripts\python.exe` | Chạy bước tạo môi trường ở mục 3. |
| Thiếu hoặc sai trọng số | Dùng bản đầy đủ hoặc nạp ZIP rồi chạy `check_package.py --with-models`. |
| Không tải được trọng số | Kiểm tra Internet và bản phát hành; dùng ZIP cục bộ theo mục 5. |
| BEATs đang nạp | Chờ thông báo sẵn sàng; không bấm chạy nhiều lần liên tục. |
| Cổng đang được dùng | Chạy `app.py --port 7871`; giữ phần đường dẫn Python phía trước như mục 3. |
| Trình duyệt không tự mở | Mở link localhost được in; có thể dùng `--no-browser` để mở thủ công. |

Mặc định app bind `0.0.0.0`; nếu chỉ cần truy cập nội bộ trên máy,
có thể đổi `server_name` trong `app.py` thành `127.0.0.1`.

## 9. Phương pháp, kết quả và dữ liệu khóa luận

BEATs đạt Exact Match **87,96%**, Micro-F1 **97,12%** trên 5.931 mẫu ID.
ResCNN đạt đúng số nhãn **93,95%**. OOD BEATs phát hiện 158/160,
báo nhầm 4/5.931 ID. Các số này là kết quả đã lưu, không phải kết quả sinh mới khi cài app.

- [Phương pháp, kết quả và giới hạn](docs/PHUONG_PHAP_VA_KET_QUA.md).
- [Dữ liệu và notebook](docs/DU_LIEU_VA_NOTEBOOK.md).
- [Bốn notebook chính](notebooks/README.md).
- [Trọng số ngoài Git](models/README.md).
- [Nguồn và giấy phép bên thứ ba](NOTICE.md).

Test lịch sử từng được tham khảo trong phát triển; chưa là holdout mù mới.
OOD chưa đánh giá âm lạ chồng với âm mục tiêu. So sánh là giữa các cấu hình hoàn chỉnh.

## 10. Cấu trúc mã nguồn

```text
app.py                  Khởi động ứng dụng, kiểm tra trọng số
src/                    Giao diện, mô hình, suy luận và lịch sử
configs/                Cấu hình và manifest trọng số
models/                 Trọng số (có trong bản đầy đủ, không commit Git)
notebooks/              Notebook huấn luyện/đánh giá
training/               Pipeline CNN, trộn âm và chấm điểm
tools/                  Kiểm tra, cài ZIP và tải trọng số
docs/                   Tài liệu phương pháp, dữ liệu và hình kết quả
```

Kiểm tra mã nguồn không cần thư viện mô hình: `python tools/check_package.py`.
Lệnh này kiểm cú pháp/cấu hình, không thay thế thử suy luận hoặc xác nhận cài mới thành công.
