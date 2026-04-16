import matplotlib.pyplot as plt
import seaborn as sns
import os

# Cấu hình phong cách biểu đồ
sns.set_theme(style="whitegrid")
plt.rcParams['font.family'] = 'Segoe UI' # Hỗ trợ font hệ thống Windows đẹp hơn

def plot_revenue_trend(daily_stats, output_dir='outputs'):
    """
    Vẽ biểu đồ đường cho doanh thu theo thời gian.
    """
    plt.figure(figsize=(12, 6))
    daily_stats['Total Amount'].plot(kind='line', marker='o', color='#1f77b4')
    
    plt.title('Xu hướng Doanh thu Theo Ngày', fontsize=15, fontweight='bold')
    plt.xlabel('Ngày', fontsize=12)
    plt.ylabel('Doanh thu (VND)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(f'{output_dir}/revenue_trend.png', dpi=300)
    plt.close()
    print("Đã lưu biểu đồ xu hướng doanh thu.")

def plot_top_products(top_revenue, output_dir='outputs'):
    """
    Vẽ biểu đồ cột cho Top 5 sản phẩm theo doanh thu.
    """
    plt.figure(figsize=(10, 6))
    colors = sns.color_palette('viridis', len(top_revenue))
    top_revenue.plot(kind='bar', color=colors)
    
    plt.title('Top 5 Sản phẩm Doanh thu Cao nhất', fontsize=15, fontweight='bold')
    plt.xlabel('Sản phẩm', fontsize=12)
    plt.ylabel('Doanh thu (VND)', fontsize=12)
    plt.xticks(rotation=30, ha='right')
    plt.tight_layout()
    
    plt.savefig(f'{output_dir}/top_products_revenue.png', dpi=300)
    plt.close()
    print("Đã lưu biểu đồ top sản phẩm.")

def plot_channel_share(channel_stats, output_dir='outputs'):
    """
    Vẽ biểu đồ tròn cho tỷ lệ doanh thu theo kênh.
    """
    plt.figure(figsize=(8, 8))
    channel_stats['Total Amount'].plot(kind='pie', autopct='%1.1f%%', startangle=140, colors=['#ff9999','#66b3ff','#99ff99'])
    
    plt.title('Tỷ lệ Doanh thu Theo Kênh Bán Hàng', fontsize=15, fontweight='bold')
    plt.ylabel('')
    plt.tight_layout()
    
    plt.savefig(f'{output_dir}/channel_share.png', dpi=300)
    plt.close()
    print("Đã lưu biểu đồ tỷ lệ kênh.")
