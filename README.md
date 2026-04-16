# Dự Án Phân Tích Dữ Liệu TMĐT (Shopee/Lazada/TikTok Shop)

Chương trình Python giúp phân tích doanh thu, hiệu quả sản phẩm và dự báo đơn hàng cho các sàn thương mại điện tử.

## 🚀 Hướng dẫn cài đặt trên PyCharm

### 1. Thiết lập Môi trường ảo (Virtual Environment)
PyCharm thường tự động tạo `venv`. Nếu chưa có, hãy làm theo các bước:
1. Mở PyCharm, chọn **Settings** (Ctrl+Alt+S) -> **Project** -> **Python Interpreter**.
2. Chọn **Add Interpreter** -> **New Virtualenv Environment**.
3. Nhấn **OK**.

### 2. Cài đặt các thư viện cần thiết
Mở **Terminal** trong PyCharm và chạy lệnh sau:
```bash
pip install pandas matplotlib seaborn scikit-learn numpy
```

## 📂 Cấu trúc thư mục
- `data/`: Chứa file CSV dữ liệu đơn hàng (`ecommerce_orders.csv`).
- `scripts/`: Chứa mã nguồn xử lý logic (Data processing, Analysis, Visualization, Forecasting).
- `outputs/`: Chứa các biểu đồ kết quả (PNG).
- `main.py`: File chạy chính của chương trình.

## 📊 Các tính năng chính
1. **Giao diện hiện đại (Tkinter)**: Dashboard tích hợp biểu đồ trực tiếp, chế độ Dark Mode, tương tác mượt mà.
2. **Giả lập dữ liệu**: Tạo 1000 đơn hàng mẫu với tỷ lệ hủy đơn thực tế.
3. **Tiền xử lý**: Lọc đơn hàng thành công, tính toán doanh thu thực tế.
4. **Phân tích**: Thống kê doanh thu theo ngày/tháng, tìm Top 5 sản phẩm.
5. **Dự báo**: Sử dụng Linear Regression để dự báo số lượng đơn hàng cho 7 ngày tiếp theo.

## 🛠️ Cách chạy
Có 3 công cụ chính trong dự án:

1. **Giao diện Dashboard (Chạy chính)**:
   ```bash
   python gui_app.py
   ```
   *Dùng để phân tích, trực quan hóa và dự báo.*

2. **Công cụ Tạo dữ liệu (Data Generator Tool)**:
   ```bash
   python data_generator_tool.py
   ```
   *Dùng để tự tạo các file dữ liệu mẫu với số lượng tùy chỉnh để nhập vào Dashboard.*

3. **Chế độ Console (Chỉ xuất file)**:
   ```bash
   python main.py
   ```

---
*Lưu ý: Font chữ trong biểu đồ được tối ưu cho Windows (Segoe UI). Nếu chạy trên OS khác, vui lòng chỉnh sửa trong `scripts/visualizer.py`.*
