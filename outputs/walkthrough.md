# Báo cáo Phân tích Dữ liệu TMĐT

Dự án này đã được xây dựng hoàn chỉnh với cấu trúc chuyên nghiệp, sẵn sàng để chạy trên PyCharm.

## 📈 Kết quả Phân tích mẫu
Dưới đây là một số thống kê nhanh từ lần chạy thử nghiệm:
- **Tổng doanh thu**: ~19.5 Tỷ VND (Dữ liệu giả lập 90 ngày).
- **Tổng đơn hàng thành công**: 721 đơn.
- **Top Sản phẩm**: iPhone 15 Pro Max dẫn đầu về doanh thu.

## 🖼️ Các biểu đồ đã được tạo
Các file sau đã được lưu trong thư mục `outputs/`:
1. `revenue_trend.png`: Biểu đồ đường thể hiện biến động doanh thu hàng ngày.
2. `top_products_revenue.png`: Biểu đồ cột so sánh doanh thu Top 5 sản phẩm.
3. `channel_share.png`: Biểu đồ tròn thể hiện thị phần doanh thu giữa Shopee, Lazada và TikTok Shop.
4. `orders_forecast.png`: Biểu đồ dự báo số lượng đơn hàng cho 7 ngày tới.

## 🛠️ Hướng dẫn Kiểm tra Mã nguồn
- **Xử lý dữ liệu**: Xem tại `scripts/data_processor.py`. Mã nguồn xử lý việc loại bỏ các đơn hàng có trạng thái `Cancelled`.
- **Dự báo**: Xem tại `scripts/forecaster.py`. Sử dụng mô hình Hồi quy tuyến tính (`LinearRegression`) để tìm xu hướng tăng trưởng của đơn hàng.

## 🚀 Bước tiếp theo cho bạn
1. Mở thư mục dự án trong **PyCharm**.
2. Cài đặt thư viện theo file `requirements.txt` hoặc lệnh trong `README.md`.
3. Thay thế file `data/ecommerce_orders.csv` bằng dữ liệu thực tế từ sàn của bạn (đảm bảo đúng tên cột) để phân tích thật.
