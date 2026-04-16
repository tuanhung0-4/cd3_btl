import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

def forecast_orders(daily_stats, days_to_forecast=7, output_dir='outputs'):
    """
    Dự báo số lượng đơn hàng cho 7 ngày tiếp theo bằng Linear Regression.
    """
    # Chuẩn bị dữ liệu
    df = daily_stats.reset_index()
    df['Day_Index'] = np.arange(len(df))
    
    X = df[['Day_Index']].values
    y = df['Order Count'].values
    
    # Huấn luyện mô hình
    model = LinearRegression()
    model.fit(X, y)
    
    # Dự báo cho tương lai
    future_indices = np.arange(len(df), len(df) + days_to_forecast).reshape(-1, 1)
    forecast = model.predict(future_indices)
    
    # Tạo danh sách ngày tương lai
    last_date = df['Order Date'].iloc[-1]
    future_dates = [last_date + pd.Timedelta(days=i) for i in range(1, days_to_forecast + 1)]
    
    forecast_df = pd.DataFrame({
        'Date': future_dates,
        'Predicted Orders': forecast.round(0)
    })
    
    # Vẽ biểu đồ dự báo
    plt.figure(figsize=(12, 6))
    plt.plot(df['Order Date'], df['Order Count'], label='Thực tế', marker='o', color='blue')
    plt.plot(forecast_df['Date'], forecast_df['Predicted Orders'], label='Dự báo', marker='x', linestyle='--', color='red')
    
    plt.title(f'Dự báo Số lượng Đơn hàng trong {days_to_forecast} ngày tới', fontsize=15, fontweight='bold')
    plt.xlabel('Ngày', fontsize=12)
    plt.ylabel('Số lượng đơn hàng', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.savefig(f'{output_dir}/orders_forecast.png', dpi=300)
    plt.close()
    
    return forecast_df
