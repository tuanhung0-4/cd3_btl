import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

class DataGeneratorTool(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Công cụ Tạo dữ liệu TMĐT giả lập")
        self.geometry("500x400")
        self.configure(bg='#f1f5f9')
        
        self.setup_ui()

    def setup_ui(self):
        # Header
        header = tk.Frame(self, bg='#1e293b', pady=20)
        header.pack(fill='x')
        tk.Label(header, text="DATA GENERATOR", font=("Segoe UI", 16, "bold"), 
                 bg='#1e293b', fg='#38bdf8').pack()

        main_frame = tk.Frame(self, bg='#f1f5f9', padx=40, pady=30)
        main_frame.pack(fill='both', expand=True)

        # Số lượng dòng
        tk.Label(main_frame, text="Số lượng đơn hàng cần tạo:", font=("Segoe UI", 10), 
                 bg='#f1f5f9', fg='#475569').pack(anchor='w')
        self.row_entry = tk.Entry(main_frame, font=("Segoe UI", 12), bd=1, relief="solid")
        self.row_entry.insert(0, "1000")
        self.row_entry.pack(fill='x', pady=(5, 20))

        # Kênh bán hàng
        tk.Label(main_frame, text="Các kênh bán hàng (cách nhau bởi dấu phẩy):", font=("Segoe UI", 10), 
                 bg='#f1f5f9', fg='#475569').pack(anchor='w')
        self.channel_entry = tk.Entry(main_frame, font=("Segoe UI", 12), bd=1, relief="solid")
        self.channel_entry.insert(0, "Shopee, Lazada, TikTok Shop")
        self.channel_entry.pack(fill='x', pady=(5, 20))

        # Nút Tạo
        self.gen_btn = tk.Button(main_frame, text="Bắt đầu tạo & Lưu file", font=("Segoe UI", 12, "bold"),
                                 bg='#0ea5e9', fg='white', pady=10, cursor='hand2', 
                                 command=self.generate_data, bd=0)
        self.gen_btn.pack(fill='x', pady=10)
        
        self.gen_btn.bind("<Enter>", lambda e: self.gen_btn.config(bg='#0284c7'))
        self.gen_btn.bind("<Leave>", lambda e: self.gen_btn.config(bg='#0ea5e9'))

        # Footer
        tk.Label(self, text="Dữ liệu tạo ra sẽ tương thích hoàn toàn với Dashboard.", 
                 font=("Segoe UI", 8, "italic"), bg='#f1f5f9', fg='#94a3b8', pady=10).pack()

    def generate_data(self):
        try:
            num_rows = int(self.row_entry.get())
            channels = [c.strip() for c in self.channel_entry.get().split(',')]
            
            if num_rows <= 0: raise ValueError("Số lượng dòng phải lớn hơn 0")

            # Dialog chọn nơi lưu
            file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                    filetypes=[("CSV files", "*.csv")],
                                                    initialfile=f"mock_orders_{num_rows}.csv")
            if not file_path: return

            # Logic tạo dữ liệu
            np.random.seed(datetime.now().microsecond)
            start_date = datetime.now() - timedelta(days=90)
            
            products = {
                'iPhone 15 Pro Max': 32000000,
                'Samsung Galaxy S24 Ultra': 28000000,
                'Sony WH-1000XM5': 8500000,
                'MacBook Air M2': 25000000,
                'Logitech MX Master 3S': 2500000,
                'Keychron K2 V2': 1800000,
                'AirPods Pro 2': 5500000
            }
            product_list = list(products.keys())
            statuses = ['Success', 'Success', 'Success', 'Cancelled']

            data = []
            for i in range(num_rows):
                date = start_date + timedelta(days=np.random.randint(0, 91), minutes=np.random.randint(0, 1440))
                prod = np.random.choice(product_list)
                
                data.append({
                    'Order Date': date.strftime('%Y-%m-%d %H:%M:%S'),
                    'Order ID': f'ORD-{100000 + i}',
                    'Product Name': prod,
                    'Quantity': np.random.randint(1, 4),
                    'Unit Price': products[prod],
                    'Status': np.random.choice(statuses),
                    'Channel': np.random.choice(channels)
                })

            df = pd.DataFrame(data)
            df.to_csv(file_path, index=False, encoding='utf-8-sig')
            
            messagebox.showinfo("Thành công", f"Đã tạo xong {num_rows} dòng dữ liệu!\nLưu tại: {file_path}")
            
        except ValueError as e:
            messagebox.showerror("Lỗi nhập liệu", str(e))
        except Exception as e:
            messagebox.showerror("Lỗi hệ thống", f"Có lỗi xảy ra: {e}")

if __name__ == "__main__":
    app = DataGeneratorTool()
    app.mainloop()
