import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import seaborn as sns
from scripts.data_processor import generate_mock_data, clean_data, save_cleaned_data
from scripts.analyzer import analyze_revenue, analyze_products, analyze_channels
from scripts.forecaster import forecast_orders
import os

# Cấu hình màu sắc hiện đại
COLORS = {
    'bg': '#0f172a',      # Slate 900
    'sidebar': '#1e293b', # Slate 800
    'card': '#334155',    # Slate 700
    'accent': '#38bdf8',  # Sky 400
    'text': '#f8fafc',    # Slate 50
    'success': '#4ade80', # Green 400
    'warning': '#fbbf24'  # Amber 400
}

class EcommerceDashboard(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("E-commerce Analytics Dashboard Pro")
        self.geometry("1200x800")
        self.configure(bg=COLORS['bg'])

        # Biến lưu trữ dữ liệu
        self.df = None
        self.daily_stats = None
        
        self.setup_ui()
        self.load_initial_data()

    def setup_ui(self):
        """Khởi tạo giao diện chính"""
        # Sidebar
        self.sidebar = tk.Frame(self, bg=COLORS['sidebar'], width=250)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Logo/Title trong sidebar
        title_label = tk.Label(self.sidebar, text="EC-ANALYZER", font=("Segoe UI", 18, "bold"), 
                              bg=COLORS['sidebar'], fg=COLORS['accent'], pady=30)
        title_label.pack()

        # Buttons trong sidebar
        self.create_sidebar_btn("Tổng quan Dashboard", self.show_dashboard)
        self.create_sidebar_btn("Doanh thu & Số đơn", self.show_revenue_analysis)
        self.create_sidebar_btn("Hiệu quả sản phẩm", self.show_product_analysis)
        self.create_sidebar_btn("Dự báo (7 ngày)", self.run_forecast)
        
        tk.Frame(self.sidebar, height=40, bg=COLORS['sidebar']).pack() # Spacer
        
        self.create_sidebar_btn("Nhập dữ liệu (.csv)", self.import_data)
        self.create_sidebar_btn("Xuất dữ liệu sạch", self.export_data)
        self.create_sidebar_btn("Giả lập dữ liệu", self.refresh_data)
        self.create_sidebar_btn("Thoát", self.quit)

        # Main Content Area
        self.main_container = tk.Frame(self, bg=COLORS['bg'], padx=30, pady=20)
        self.main_container.pack(side="right", fill="both", expand=True)

        # Header
        header_frame = tk.Frame(self.main_container, bg=COLORS['bg'])
        header_frame.pack(fill="x", pady=(0, 20))
        
        self.header_title = tk.Label(header_frame, text="Tổng quan kinh doanh", 
                                    font=("Segoe UI", 24, "bold"), bg=COLORS['bg'], fg=COLORS['text'])
        self.header_title.pack(side="left")

        # Stats Cards Frame
        self.stats_frame = tk.Frame(self.main_container, bg=COLORS['bg'])
        self.stats_frame.pack(fill="x", pady=10)

        # Chart Frame
        self.chart_frame = tk.Frame(self.main_container, bg=COLORS['bg'])
        self.chart_frame.pack(fill="both", expand=True)

    def create_sidebar_btn(self, text, command):
        btn = tk.Button(self.sidebar, text=text, font=("Segoe UI", 11), bg=COLORS['sidebar'], 
                        fg=COLORS['text'], activebackground=COLORS['accent'], activeforeground=COLORS['sidebar'],
                        bd=0, pady=15, cursor="hand2", command=command)
        btn.pack(fill="x", padx=10, pady=5)
        
        btn.bind("<Enter>", lambda e: btn.config(bg=COLORS['card']))
        btn.bind("<Leave>", lambda e: btn.config(bg=COLORS['sidebar']))

    def create_card(self, parent, title, value, color):
        card = tk.Frame(parent, bg=COLORS['card'], padx=20, pady=15, highlightthickness=1, highlightbackground=color)
        card.pack(side="left", padx=10, fill="both", expand=True)
        
        tk.Label(card, text=title, font=("Segoe UI", 10), bg=COLORS['card'], fg="#cbd5e1").pack(anchor="w")
        tk.Label(card, text=value, font=("Segoe UI", 16, "bold"), bg=COLORS['card'], fg=color).pack(anchor="w", pady=(5,0))
        return card

    def load_initial_data(self):
        """Tải dữ liệu ban đầu"""
        try:
            raw_df = generate_mock_data()
            self.df = clean_data(raw_df)
            self.update_stats()
            self.show_dashboard()
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải dữ liệu: {e}")

    def update_stats(self):
        """Cập nhật các thẻ thông số"""
        for widget in self.stats_frame.winfo_children():
            widget.destroy()

        total_rev = f"{self.df['Total Amount'].sum():,.0f} VND"
        total_orders = f"{len(self.df):,}"
        avg_order = f"{self.df['Total Amount'].mean():,.0f} VND"

        self.create_card(self.stats_frame, "TỔNG DOANH THU", total_rev, COLORS['accent'])
        self.create_card(self.stats_frame, "TỔNG ĐƠN HÀNG", total_orders, COLORS['success'])
        self.create_card(self.stats_frame, "GIÁ TRỊ TB/ĐƠN", avg_order, COLORS['warning'])

    def show_dashboard(self):
        """Hiển thị tổng quan nhanh"""
        self.clear_main_area()
        self.header_title.config(text="Tổng quan Dashboard")
        self.update_stats()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5), facecolor=COLORS['bg'])
        fig.subplots_adjust(wspace=0.3, bottom=0.2)

        # 1. Doanh thu theo ngày
        daily_stats, _ = analyze_revenue(self.df)
        self.daily_stats = daily_stats
        
        ax1.plot(daily_stats.index, daily_stats['Total Amount'], marker='o', color=COLORS['accent'], linewidth=2)
        ax1.set_title("Biến động Doanh thu", color=COLORS['text'], fontweight='bold')
        ax1.set_facecolor(COLORS['sidebar'])
        ax1.tick_params(colors=COLORS['text'], labelsize=8)
        plt.setp(ax1.get_xticklabels(), rotation=45)

        # 2. Tỷ lệ đơn hàng theo kênh (Pie Chart)
        channel_stats = analyze_channels(self.df)
        
        # Lấy danh sách channel và sinh bảng màu tự động
        channels = channel_stats.index.tolist()
        palette = sns.color_palette("husl", len(channels))
        
        # Vẽ biểu đồ tròn dựa trên Số lượng đơn hàng (Order Count)
        wedges, texts, autotexts = ax2.pie(
            channel_stats['Order Count'], 
            labels=channels,
            autopct='%1.1f%%', 
            startangle=140,
            colors=palette,
            textprops={'color': COLORS['text']}
        )
        
        # Tùy chỉnh text label để dễ nhìn
        plt.setp(autotexts, size=8, weight="bold")
        plt.setp(texts, size=9)
        
        ax2.set_title("Thị phần Kênh bán (Số đơn)", color=COLORS['text'], fontweight='bold')
        ax2.set_ylabel('')

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def show_revenue_analysis(self):
        """Phân tích chuyên sâu Doanh thu & Số đơn hàng"""
        self.clear_main_area()
        self.header_title.config(text="Phân tích Doanh thu & Số đơn")
        
        # Thẻ thông tin nhanh chuyên sâu
        daily_stats, _ = analyze_revenue(self.df)
        max_rev = daily_stats['Total Amount'].max()
        avg_orders = daily_stats['Order Count'].mean()
        
        info_frame = tk.Frame(self.chart_frame, bg=COLORS['bg'])
        info_frame.pack(fill='x', pady=10)
        self.create_card(info_frame, "DOANH THU CAO NHẤT/NGÀY", f"{max_rev:,.0f} VND", COLORS['warning'])
        self.create_card(info_frame, "TRUNG BÌNH ĐƠN/NGÀY", f"{avg_orders:.1f} đơn", COLORS['accent'])

        # Biểu đồ kết hợp
        fig, ax1 = plt.subplots(figsize=(10, 6), facecolor=COLORS['bg'])
        ax1.set_facecolor(COLORS['sidebar'])
        
        # Vẽ doanh thu (Line)
        ax1.plot(daily_stats.index, daily_stats['Total Amount'], color=COLORS['accent'], label='Doanh thu', linewidth=3)
        ax1.set_ylabel('Doanh thu (VND)', color=COLORS['accent'], fontweight='bold')
        ax1.tick_params(axis='y', labelcolor=COLORS['accent'])
        
        # Vẽ số đơn (Bar) trên cùng 1 trục hoặc trục phụ
        ax2 = ax1.twinx()
        ax2.bar(daily_stats.index, daily_stats['Order Count'], alpha=0.3, color=COLORS['success'], label='Số đơn hàng')
        ax2.set_ylabel('Số lượng đơn hàng', color=COLORS['success'], fontweight='bold')
        ax2.tick_params(axis='y', labelcolor=COLORS['success'])
        
        ax1.set_title("Tương quan Doanh thu và Số lượng đơn hàng", color=COLORS['text'], fontsize=14, fontweight='bold')
        ax1.tick_params(axis='x', rotation=45, colors=COLORS['text'])
        for spine in ax1.spines.values(): spine.set_edgecolor(COLORS['card'])

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, pady=10)

    def show_product_analysis(self):
        """Phân tích chuyên sâu Hiệu quả sản phẩm"""
        self.clear_main_area()
        self.header_title.config(text="Phân tích Hiệu quả sản phẩm")
        
        top_rev, top_qty = analyze_products(self.df)
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6), facecolor=COLORS['bg'])
        fig.subplots_adjust(bottom=0.3, wspace=0.4)

        # 1. Top sản phẩm theo doanh thu
        top_rev.plot(kind='barh', ax=ax1, color=sns.color_palette("viridis", 5))
        ax1.set_title("Top 5 Sản phẩm - Doanh thu", color=COLORS['text'], fontweight='bold')
        ax1.set_facecolor(COLORS['sidebar'])
        ax1.tick_params(colors=COLORS['text'], labelsize=9)
        ax1.invert_yaxis()

        # 2. Top sản phẩm theo số lượng
        top_qty.plot(kind='barh', ax=ax2, color=sns.color_palette("magma", 5))
        ax2.set_title("Top 5 Sản phẩm - Số lượng", color=COLORS['text'], fontweight='bold')
        ax2.set_facecolor(COLORS['sidebar'])
        ax2.tick_params(colors=COLORS['text'], labelsize=9)
        ax2.invert_yaxis()

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def clear_main_area(self):
        """Xóa vùng hiển thị cũ trước khi vẽ vùng mới"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        # Cũng có thể reset stats_frame nếu cần
        for widget in self.stats_frame.winfo_children():
            widget.destroy()

    def run_forecast(self):
        """Chạy dự báo và hiển thị kết quả"""
        daily_stats, _ = analyze_revenue(self.df) # Đảm bảo có data mới nhất
        self.clear_main_area()

        self.header_title.config(text="Dự báo 7 ngày tiếp theo")
        
        # Gọi logic dự báo
        f_df = forecast_orders(self.daily_stats)
        
        # Vẽ biểu đồ dự báo
        fig, ax = plt.subplots(figsize=(10, 5), facecolor=COLORS['bg'])
        ax.set_facecolor(COLORS['sidebar'])
        
        # Thực tế
        ax.plot(self.daily_stats.index, self.daily_stats['Order Count'], label='Thực tế', 
                marker='o', color=COLORS['accent'])
        # Dự báo
        ax.plot(f_df['Date'], f_df['Predicted Orders'], label='Dự báo', 
                marker='x', linestyle='--', color=COLORS['warning'])
        
        ax.set_title("Dự báo Số lượng Đơn hàng", color=COLORS['text'], fontsize=12)
        ax.tick_params(colors=COLORS['text'])
        ax.legend()
        for spine in ax.spines.values(): spine.set_edgecolor(COLORS['card'])

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def refresh_data(self):
        """Tạo dữ liệu mới và cập nhật UI"""
        if messagebox.askyesno("Xác nhận", "Bạn có muốn tạo bộ dữ liệu giả lập mới không?"):
            self.load_initial_data()
            messagebox.showinfo("Thành công", "Đã cập nhật dữ liệu mới!")

    def import_data(self):
        """Nhập dữ liệu từ file CSV bên ngoài"""
        file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if file_path:
            try:
                raw_df = pd.read_csv(file_path)
                # Kiểm tra cột tối thiểu
                required_cols = ['Order Date', 'Quantity', 'Unit Price', 'Status', 'Product Name']
                if not all(col in raw_df.columns for col in required_cols):
                    messagebox.showerror("Lỗi", f"File thiếu các cột cần thiết: {required_cols}")
                    return
                
                self.df = clean_data(raw_df)
                self.update_stats()
                self.show_dashboard()
                messagebox.showinfo("Thành công", "Đã nhập và làm sạch dữ liệu từ file!")
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể đọc file: {e}")

    def export_data(self):
        """Xuất dữ liệu đã làm sạch ra file CSV"""
        if self.df is None:
            messagebox.showwarning("Cảnh báo", "Không có dữ liệu để xuất!")
            return
            
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", 
                                                filetypes=[("CSV files", "*.csv")],
                                                initialfile="cleaned_ecommerce_data.csv")
        if file_path:
            try:
                save_cleaned_data(self.df, file_path)
                messagebox.showinfo("Thành công", f"Đã xuất dữ liệu tại:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể lưu file: {e}")

if __name__ == "__main__":
    app = EcommerceDashboard()
    app.mainloop()
