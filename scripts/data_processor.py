import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_mock_data(output_path='data/ecommerce_orders.csv'):
    """
    Giả lập dữ liệu đơn hàng TMĐT cho Shopee/Lazada/TikTok Shop.
    """
    np.random.seed(42)
    start_date = datetime.now() - timedelta(days=90)
    
    # Danh mục sản phẩm giả lập
    products = {
        'iPhone 15 Pro Max': 32000000,
        'Samsung Galaxy S24 Ultra': 28000000,
        'Sony WH-1000XM5': 8500000,
        'MacBook Air M2': 25000000,
        'Logitech MX Master 3S': 2500000,
        'Keychron K2 V2': 1800000,
        'AirPods Pro 2': 5500000,
        'Nintendo Switch OLED': 8000000
    }
    product_list = list(products.keys())
    channels = ['Shopee', 'Lazada', 'TikTok Shop']
    statuses = ['Success', 'Success', 'Success', 'Cancelled'] # Tỷ lệ hủy ~25%

    data = []
    for i in range(1000):
        date = start_date + timedelta(days=np.random.randint(0, 91), minutes=np.random.randint(0, 1440))
        prod = np.random.choice(product_list)
        qty = np.random.randint(1, 4)
        price = products[prod]
        
        data.append({
            'Order Date': date.strftime('%Y-%m-%d %H:%M:%S'),
            'Order ID': f'ORD-{100000 + i}',
            'Product Name': prod,
            'Quantity': qty,
            'Unit Price': price,
            'Status': np.random.choice(statuses),
            'Channel': np.random.choice(channels)
        })

    df = pd.DataFrame(data)
    
    # Đảm bảo thư mục tồn tại
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"Đã tạo dữ liệu giả lập tại: {output_path}")
    return df

def clean_data(df):
    """
    Tiền xử lý dữ liệu: Chuyển đổi ngày, lọc đơn hủy, tính thành tiền.
    """
    # 1. Chuyển đổi định dạng ngày tháng
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    
    # 2. Loại bỏ đơn hủy
    df_clean = df[df['Status'] == 'Success'].copy()
    
    # 3. Tính cột Thành tiền (Doanh thu)
    df_clean['Total Amount'] = df_clean['Quantity'] * df_clean['Unit Price']
    
    print("Đã hoàn thành tiền xử lý dữ liệu.")
    return df_clean

def save_cleaned_data(df, output_path='outputs/cleaned_data.csv'):
    """
    Lưu DataFrame đã làm sạch ra file CSV.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"Đã xuất dữ liệu sạch tại: {output_path}")
    return output_path

if __name__ == "__main__":
    raw_df = generate_mock_data()
    clean_df = clean_data(raw_df)
    print(clean_df.head())
