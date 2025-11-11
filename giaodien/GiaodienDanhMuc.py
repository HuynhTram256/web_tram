import tkinter as tk
from tkinter import ttk, messagebox
import pymysql

# =============================
# HÀM KẾT NỐI MYSQL
# =============================
def connect_mysql():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="",  # Đổi nếu cần
            database="qlthuocankhang",  # ⚠️ Thay tên database
            charset="utf8mb4"
        )
        return conn
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể kết nối MySQL: {e}")
        return None

# =============================
# CÁC HÀM XỬ LÝ DỮ LIỆU
# =============================

def load_data():
    """Hiển thị toàn bộ danh mục trong Treeview"""
    for row in tree.get_children():
        tree.delete(row)

    conn = connect_mysql()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT madm, tendm, mota FROM danhmuc")
        for row in cursor.fetchall():
            tree.insert("", tk.END, values=row)
        cursor.close()
        conn.close()


def add_danhmuc():
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()
    if ten == "":
        messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập tên danh mục!")
        return

    conn = connect_mysql()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO danhmuc (tendm, mota) VALUES (%s, %s)", (ten, mota))
        conn.commit()
        cursor.close()
        conn.close()
        load_data()
        entry_ten.delete(0, tk.END)
        entry_mota.delete(0, tk.END)
        messagebox.showinfo("Thành công", "Đã thêm danh mục mới!")


def delete_danhmuc():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục cần xóa!")
        return

    madm = tree.item(selected)["values"][0]
    if messagebox.askyesno("Xác nhận", f"Bạn có chắc muốn xóa danh mục có mã {madm}?"):
        conn = connect_mysql()
        if conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM danhmuc WHERE madm = %s", (madm,))
            conn.commit()
            cursor.close()
            conn.close()
            load_data()
            messagebox.showinfo("Thành công", f"Đã xóa danh mục {madm}!")


def update_danhmuc():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục cần sửa!")
        return

    madm = tree.item(selected)["values"][0]
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()

    if ten == "":
        messagebox.showwarning("Thiếu thông tin", "Tên danh mục không được để trống!")
        return

    conn = connect_mysql()
    if conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE danhmuc SET tendm=%s, mota=%s WHERE madm=%s", (ten, mota, madm))
        conn.commit()
        cursor.close()
        conn.close()
        load_data()
        messagebox.showinfo("Thành công", "Đã cập nhật danh mục!")


def on_row_selected(event):
    """Hiển thị dữ liệu lên ô nhập khi chọn dòng"""
    selected = tree.focus()
    if selected:
        madm, tendm, mota = tree.item(selected)["values"]
        entry_ten.delete(0, tk.END)
        entry_ten.insert(0, tendm)
        entry_mota.delete(0, tk.END)
        entry_mota.insert(0, mota)


# =============================
# GIAO DIỆN TKINTER
# =============================

root = tk.Tk()
root.title("Quản lý Danh Mục - Python Tkinter + MySQL")
root.geometry("700x480")
root.resizable(False, False)

# --- Tiêu đề ---
tk.Label(root, text="📂 QUẢN LÝ DANH MỤC", font=("Arial", 16, "bold")).pack(pady=10)

# --- Khung nhập liệu ---
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="Tên danh mục:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_ten = tk.Entry(frame_input, width=40)
entry_ten.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Mô tả:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_mota = tk.Entry(frame_input, width=40)
entry_mota.grid(row=1, column=1, padx=5, pady=5)

# --- Nút chức năng ---
frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="➕ Thêm", width=12, command=add_danhmuc).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="✏️ Sửa", width=12, command=update_danhmuc).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="🗑️ Xóa", width=12, command=delete_danhmuc).grid(row=0, column=2, padx=5)
tk.Button(frame_btn, text="🔄 Tải lại", width=12, command=load_data).grid(row=0, column=3, padx=5)

# --- Bảng hiển thị ---
columns = ("madm", "tendm", "mota")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)
tree.heading("madm", text="Mã DM")
tree.heading("tendm", text="Tên danh mục")
tree.heading("mota", text="Mô tả")

tree.column("madm", width=70, anchor=tk.CENTER)
tree.column("tendm", width=200)
tree.column("mota", width=350)

tree.pack(padx=10, pady=10, fill=tk.BOTH)
tree.bind("<<TreeviewSelect>>", on_row_selected)

# --- Tải dữ liệu lần đầu ---
load_data()

root.mainloop()
