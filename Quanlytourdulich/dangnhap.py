import tkinter as tk
from tkinter import messagebox
from database import ket_noi

# =========================================
# KIỂM TRA ĐĂNG NHẬP
# =========================================

def kiem_tra_dang_nhap():

    username = entry_user.get()
    password = entry_pass.get()

    # Kiểm tra rỗng

    if username == "" or password == "":

        messagebox.showerror(
            "Lỗi",
            "Vui lòng nhập đầy đủ thông tin!"
        )

        return

    try:

        conn = ket_noi()

        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM taikhoan
        WHERE username=%s AND password=%s
        """, (username, password))

        user = cursor.fetchone()

        conn.close()

        # =====================================
        # ĐĂNG NHẬP THÀNH CÔNG
        # =====================================

        if user:

            messagebox.showinfo(
                "Thông Báo",
                "Đăng nhập thành công!"
            )

            # Đóng cửa sổ đăng nhập

            root.destroy()

            # Mở giao diện chính

            from giaodien import mo_giao_dien

            mo_giao_dien()

        else:

            messagebox.showerror(
                "Lỗi",
                "Sai tài khoản hoặc mật khẩu!"
            )

    except Exception as loi:

        messagebox.showerror(
            "Lỗi",
            str(loi)
        )

# =========================================
# HIỆN / ẨN MẬT KHẨU
# =========================================

def hien_mat_khau():

    if check_var.get() == 1:

        entry_pass.config(show="")

    else:

        entry_pass.config(show="*")

# =========================================
# GIAO DIỆN ĐĂNG NHẬP
# =========================================

def mo_dang_nhap():

    global root
    global entry_user
    global entry_pass
    global check_var

    root = tk.Tk()

    root.title("Đăng Nhập Hệ Thống")

    root.geometry("500x500")

    root.config(bg="#EAF4FF")

    root.resizable(False, False)

    # =====================================
    # HEADER
    # =====================================

    header = tk.Frame(
        root,
        bg="#2563EB",
        height=90
    )

    header.pack(fill="x")

    title = tk.Label(
        header,
        text="PHẦN MỀM QUẢN LÝ TOUR DU LỊCH",
        font=("Arial", 18, "bold"),
        bg="#2563EB",
        fg="white"
    )

    title.pack(pady=25)

    # =====================================
    # FRAME LOGIN
    # =====================================

    frame = tk.Frame(
        root,
        bg="white",
        bd=2,
        relief="solid"
    )

    frame.place(
        x=50,
        y=120,
        width=400,
        height=320
    )

    # =====================================
    # TIÊU ĐỀ LOGIN
    # =====================================

    lbl_login = tk.Label(
        frame,
        text="ĐĂNG NHẬP",
        font=("Arial", 18, "bold"),
        bg="white",
        fg="#2563EB"
    )

    lbl_login.pack(pady=15)

    # =====================================
    # USERNAME
    # =====================================

    lbl_user = tk.Label(
        frame,
        text="Tên Đăng Nhập",
        font=("Arial", 11, "bold"),
        bg="white"
    )

    lbl_user.pack(anchor="w", padx=40)

    entry_user = tk.Entry(
        frame,
        font=("Arial", 12),
        width=30
    )

    entry_user.pack(pady=8, ipady=5)

    # =====================================
    # PASSWORD
    # =====================================

    lbl_pass = tk.Label(
        frame,
        text="Mật Khẩu",
        font=("Arial", 11, "bold"),
        bg="white"
    )

    lbl_pass.pack(anchor="w", padx=40, pady=(10, 0))

    entry_pass = tk.Entry(
        frame,
        font=("Arial", 12),
        width=30,
        show="*"
    )

    entry_pass.pack(pady=8, ipady=5)

    # =====================================
    # CHECKBOX
    # =====================================

    check_var = tk.IntVar()

    check_show = tk.Checkbutton(
        frame,
        text="Hiện mật khẩu",
        variable=check_var,
        command=hien_mat_khau,
        bg="white",
        font=("Arial", 10)
    )

    check_show.pack()

    # =====================================
    # NÚT ĐĂNG NHẬP
    # =====================================

    btn_login = tk.Button(
        frame,
        text="ĐĂNG NHẬP",
        font=("Arial", 12, "bold"),
        bg="#16A34A",
        fg="white",
        width=20,
        height=2,
        bd=0,
        cursor="hand2",
        command=kiem_tra_dang_nhap
    )

    btn_login.pack(pady=20)

    root.mainloop()