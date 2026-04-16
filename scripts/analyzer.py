import pandas as pd

def analyze_revenue(df):
    """
    Phân tích doanh thu và số lượng đơn hàng theo ngày.
    """
    # Group theo ngày
    daily_stats = df.groupby(df['Order Date'].dt.date).agg({
        'Total Amount': 'sum',
        'Order ID': 'count',
        'Quantity': 'sum'
    }).rename(columns={'Order ID': 'Order Count'})
    
    # Group theo tháng
    df['Month-Year'] = df['Order Date'].dt.to_period('M')
    monthly_stats = df.groupby('Month-Year').agg({
        'Total Amount': 'sum',
        'Order Count' if 'Order Count' in df.columns else 'Order ID': 'count'
    })
    
    return daily_stats, monthly_stats

def analyze_products(df):
    """
    Tìm Top 5 sản phẩm bán chạy nhất theo doanh thu và số lượng.
    """
    # Top 5 theo doanh thu
    top_revenue = df.groupby('Product Name')['Total Amount'].sum().nlargest(5)
    
    # Top 5 theo số lượng
    top_quantity = df.groupby('Product Name')['Quantity'].sum().nlargest(5)
    
    return top_revenue, top_quantity

def analyze_channels(df):
    """
    Phân tích hiệu quả theo kênh bán hàng.
    """
    channel_stats = df.groupby('Channel').agg({
        'Total Amount': 'sum',
        'Order ID': 'count'
    }).rename(columns={'Order ID': 'Order Count'})
    
    return channel_stats
