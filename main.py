import pandas as pd
from scripts.data_processor import generate_mock_data, clean_data
from scripts.analyzer import analyze_revenue, analyze_products, analyze_channels
from scripts.visualizer import plot_revenue_trend, plot_top_products, plot_channel_share
from scripts.forecaster import forecast_orders
import os

def main():
    print("=== CHƯƠNG TRÌNH PHÂN TÍCH DỮ LIỆU TMĐT ===")
    
    # Bước 1: Giả lập/Làm sạch dữ liệu
    print("\n[Bước 1] Đang chuẩn bị dữ liệu...")
    raw_df = generate_mock_data('data/ecommerce_orders.csv')
    df = clean_data(raw_df)
    
    # Bước 2: Phân tích Doanh thu & Đơn hàng
    print("[Bước 2] Đang phân tích doanh thu...")
    daily_stats, monthly_stats = analyze_revenue(df)
    print(f"Tổng doanh thu: {df['Total Amount'].sum():,.0f} VND")
    print(f"Tổng số đơn hàng thành công: {len(df)}")
    
    # Bước 3: Hiệu quả sản phẩm
    print("[Bước 3] Đang phân tích hiệu quả sản phẩm...")
    top_revenue, top_quantity = analyze_products(df)
    print("\nTop 5 sản phẩm theo doanh thu:")
    print(top_revenue)
    
    # Bước 4: Trực quan hóa
    print("\n[Bước 4] Đang tạo các biểu đồ biểu diễn...")
    plot_revenue_trend(daily_stats)
    plot_top_products(top_revenue)
    
    channel_stats = analyze_channels(df)
    plot_channel_share(channel_stats)
    
    # Bước 5: Dự báo (Forecasting)
    print("[Bước 5] Đang thực hiện dự báo 7 ngày tới...")
    forecast_df = forecast_orders(daily_stats)
    print("\nDự báo số lượng đơn hàng:")
    print(forecast_df)
    
    print("\n=== HOÀN THÀNH! Kiểm tra kết quả trong thư mục 'outputs/' ===")

if __name__ == "__main__":
    main()
