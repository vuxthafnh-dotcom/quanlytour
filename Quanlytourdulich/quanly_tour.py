from tkinter import ttk, messagebox
import tkinter as tk
import customtkinter as ctk
from database import ket_noi

# =========================================
# THEME
# =========================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

BG = "#F1F5F9"
SIDEBAR = "#0F2C59"

CARD = "#FFFFFF"

PRIMARY = "#2563EB"
PRIMARY_DK = "#1D4ED8"

SUCCESS = "#059669"
SUCCESS_DK = "#047857"

DANGER = "#DC2626"
DANGER_DK = "#B91C1C"

WARNING = "#F59E0B"
WARNING_DK = "#D97706"

ACCENT = "#3B82F6"

TEXT = "#0F172A"
TEXT_MUTED = "#64748B"

BORDER = "#E2E8F0"

FONT = "Segoe UI"

# =========================================
# HIỂN THỊ TOUR
# =========================================

def hien_thi_tour():

    for item in bang_tour.get_children():
        bang_tour.delete(item)

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                ten_tour,
                dia_diem,
                gia_tour,
                ngay_khoi_hanh,
                so_nguoi
            FROM tours
            ORDER BY id DESC
        """)

        data = cursor.fetchall()

        for i, row in enumerate(data):

            tag = "even" if i % 2 == 0 else "odd"

            gia = f"{int(row[3]):,} ₫".replace(",", ".")

            values = (
                row[0],
                row[1],
                row[2],
                gia,
                row[4],
                row[5]
            )

            bang_tour.insert(
                "",
                "end",
                values=values,
                tags=(tag,)
            )

        lbl_tong_tour.configure(
            text=str(len(data))
        )

        conn.close()

    except Exception as e:

        messagebox.showerror(
            "Lỗi",
            str(e)
        )

# =========================================
# THÊM TOUR
# =========================================

def them_tour():

    ten = entry_ten.get().strip()
    dia_diem = entry_diadiem.get().strip()
    gia = entry_gia.get().strip()
    ngay = entry_ngay.get().strip()
    so_nguoi = entry_songuoi.get().strip()

    if ten == "" or dia_diem == "":
        messagebox.showerror(
            "Lỗi",
            "Vui lòng nhập đầy đủ dữ liệu"
        )
        return

    try:

        gia = int(gia)
        so_nguoi = int(so_nguoi)

    except:

        messagebox.showerror(
            "Lỗi",
            "Giá tour và số người phải là số"
        )
        return

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            INSERT INTO tours
            (
                ten_tour,
                dia_diem,
                gia_tour,
                ngay_khoi_hanh,
                so_nguoi
            )
            VALUES (%s,%s,%s,%s,%s)
        """

        cursor.execute(sql, (

            ten,
            dia_diem,
            gia,
            ngay,
            so_nguoi

        ))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Thêm tour thành công"
        )

        hien_thi_tour()
        lam_moi()

    except Exception as e:

        messagebox.showerror(
            "Lỗi",
            str(e)
        )

# =========================================
# SỬA TOUR
# =========================================

def sua_tour():

    selected = bang_tour.focus()

    if not selected:

        messagebox.showwarning(
            "Thông Báo",
            "Vui lòng chọn tour"
        )

        return

    data = bang_tour.item(selected)["values"]

    ma_tour = data[0]

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            UPDATE tours
            SET
                ten_tour=%s,
                dia_diem=%s,
                gia_tour=%s,
                ngay_khoi_hanh=%s,
                so_nguoi=%s
            WHERE id=%s
        """

        cursor.execute(sql, (

            entry_ten.get(),
            entry_diadiem.get(),
            entry_gia.get(),
            entry_ngay.get(),
            entry_songuoi.get(),
            ma_tour

        ))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Cập nhật thành công"
        )

        hien_thi_tour()
        lam_moi()

    except Exception as e:

        messagebox.showerror(
            "Lỗi",
            str(e)
        )

# =========================================
# XÓA TOUR
# =========================================

def xoa_tour():

    selected = bang_tour.focus()

    if not selected:
        return

    data = bang_tour.item(selected)["values"]

    ma_tour = data[0]

    xac_nhan = messagebox.askyesno(
        "Xác Nhận",
        "Bạn có chắc muốn xóa tour này?"
    )

    if not xac_nhan:
        return

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM tours WHERE id=%s",
            (ma_tour,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Xóa tour thành công"
        )

        hien_thi_tour()
        lam_moi()

    except Exception as e:

        messagebox.showerror(
            "Lỗi",
            str(e)
        )

# =========================================
# TÌM KIẾM
# =========================================

def tim_kiem(event=None):

    tukhoa = entry_timkiem.get().strip()

    for item in bang_tour.get_children():
        bang_tour.delete(item)

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            SELECT *
            FROM tours
            WHERE ten_tour LIKE %s
               OR dia_diem LIKE %s
        """

        cursor.execute(sql, (

            "%" + tukhoa + "%",
            "%" + tukhoa + "%"

        ))

        data = cursor.fetchall()

        for i, row in enumerate(data):

            tag = "even" if i % 2 == 0 else "odd"

            gia = f"{int(row[3]):,} ₫".replace(",", ".")

            values = (
                row[0],
                row[1],
                row[2],
                gia,
                row[4],
                row[5]
            )

            bang_tour.insert(
                "",
                "end",
                values=values,
                tags=(tag,)
            )

        conn.close()

    except Exception as e:

        messagebox.showerror(
            "Lỗi",
            str(e)
        )

# =========================================
# CHỌN DỮ LIỆU
# =========================================

def chon_du_lieu(event):

    selected = bang_tour.focus()

    if not selected:
        return

    data = bang_tour.item(selected)["values"]

    lam_moi()

    entry_ten.insert(0, data[1])
    entry_diadiem.insert(0, data[2])

    gia = str(data[3]).replace(" ₫", "").replace(".", "")
    entry_gia.insert(0, gia)

    entry_ngay.insert(0, data[4])
    entry_songuoi.insert(0, data[5])

# =========================================
# LÀM MỚI
# =========================================

def lam_moi():

    entry_ten.delete(0, tk.END)
    entry_diadiem.delete(0, tk.END)
    entry_gia.delete(0, tk.END)
    entry_ngay.delete(0, tk.END)
    entry_songuoi.delete(0, tk.END)

# =========================================
# INPUT
# =========================================

def tao_input(parent, text, row, col):

    frame = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )

    frame.grid(
        row=row,
        column=col,
        padx=15,
        pady=10,
        sticky="ew"
    )

    lbl = ctk.CTkLabel(
        frame,
        text=text,
        font=(FONT, 12, "bold"),
        text_color=TEXT
    )

    lbl.pack(anchor="w")

    entry = ctk.CTkEntry(
        frame,
        height=42,
        corner_radius=10,
        border_width=1,
        border_color=BORDER
    )

    entry.pack(fill="x", pady=5)

    return entry

# =========================================
# BUTTON
# =========================================

def tao_button(parent, text, color, hover, command):

    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=color,
        hover_color=hover,
        height=42,
        corner_radius=10,
        font=(FONT, 12, "bold")
    )

# =========================================
# GIAO DIỆN
# =========================================

def mo_quanly_tour():

    global bang_tour
    global entry_ten
    global entry_diadiem
    global entry_gia
    global entry_ngay
    global entry_songuoi
    global entry_timkiem
    global lbl_tong_tour

    root = ctk.CTkToplevel()

    root.title("Quản Lý Tour")
    root.geometry("1450x850")
    root.configure(fg_color=BG)

    # MAIN

    main = ctk.CTkFrame(
        root,
        fg_color=BG
    )

    main.pack(fill="both", expand=True)

    # HEADER

    header = ctk.CTkFrame(
        main,
        fg_color=SIDEBAR,
        height=100,
        corner_radius=0
    )

    header.pack(fill="x")
    header.pack_propagate(False)

    ctk.CTkLabel(
        header,
        text="✈ QUẢN LÝ TOUR DU LỊCH",
        font=(FONT, 26, "bold"),
        text_color="white"
    ).pack(
        anchor="w",
        padx=30,
        pady=(20,0)
    )

    ctk.CTkLabel(
        header,
        text="Quản lý thông tin tour chuyên nghiệp",
        font=(FONT, 12),
        text_color="#CBD5E1"
    ).pack(
        anchor="w",
        padx=30
    )

    # FORM

    form = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15,
        border_width=1,
        border_color=BORDER
    )

    form.pack(
        fill="x",
        padx=20,
        pady=20
    )

    form.grid_columnconfigure((0,1,2), weight=1)

    entry_ten = tao_input(form, "Tên Tour", 0, 0)
    entry_diadiem = tao_input(form, "Địa Điểm", 0, 1)
    entry_gia = tao_input(form, "Giá Tour", 0, 2)

    entry_ngay = tao_input(form, "Ngày Khởi Hành", 1, 0)
    entry_songuoi = tao_input(form, "Số Người", 1, 1)

    # BUTTONS

    btn_frame = ctk.CTkFrame(
        form,
        fg_color="transparent"
    )

    btn_frame.grid(
        row=2,
        column=0,
        columnspan=3,
        pady=20
    )

    tao_button(
        btn_frame,
        "➕ Thêm",
        SUCCESS,
        SUCCESS_DK,
        them_tour
    ).pack(side="left", padx=5)

    tao_button(
        btn_frame,
        "✏ Sửa",
        PRIMARY,
        PRIMARY_DK,
        sua_tour
    ).pack(side="left", padx=5)

    tao_button(
        btn_frame,
        "🗑 Xóa",
        DANGER,
        DANGER_DK,
        xoa_tour
    ).pack(side="left", padx=5)

    tao_button(
        btn_frame,
        "🔄 Làm Mới",
        WARNING,
        WARNING_DK,
        lam_moi
    ).pack(side="left", padx=5)

    # SEARCH

    search_frame = ctk.CTkFrame(
        main,
        fg_color="transparent"
    )

    search_frame.pack(
        fill="x",
        padx=20
    )

    entry_timkiem = ctk.CTkEntry(
        search_frame,
        placeholder_text="🔍 Tìm kiếm tour...",
        width=320,
        height=42,
        corner_radius=10
    )

    entry_timkiem.pack(side="right")
    entry_timkiem.bind("<KeyRelease>", tim_kiem)

    # TABLE CARD

    table_frame = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15,
        border_width=1,
        border_color=BORDER
    )

    table_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=15
    )

    # TOP INFO

    top_table = ctk.CTkFrame(
        table_frame,
        fg_color="transparent"
    )

    top_table.pack(
        fill="x",
        padx=20,
        pady=15
    )

    ctk.CTkLabel(
        top_table,
        text="📋 DANH SÁCH TOUR",
        font=(FONT, 18, "bold"),
        text_color=TEXT
    ).pack(side="left")

    lbl_tong_tour = ctk.CTkLabel(
        top_table,
        text="0",
        font=(FONT, 20, "bold"),
        text_color=PRIMARY
    )

    lbl_tong_tour.pack(side="right")

    # TABLE

    columns = (
        "Mã",
        "Tên Tour",
        "Địa Điểm",
        "Giá",
        "Ngày",
        "Số Người"
    )

    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
        "Treeview",
        rowheight=40,
        font=(FONT, 10),
        background=CARD,
        fieldbackground=CARD,
        borderwidth=0
    )

    style.configure(
        "Treeview.Heading",
        background=PRIMARY,
        foreground="white",
        font=(FONT, 10, "bold")
    )

    bang_tour = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    widths = [80, 320, 200, 160, 160, 120]

    for col, width in zip(columns, widths):

        bang_tour.heading(col, text=col)
        bang_tour.column(col, width=width, anchor="center")

    bang_tour.tag_configure(
        "even",
        background="#F8FAFC"
    )

    bang_tour.tag_configure(
        "odd",
        background="#FFFFFF"
    )

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=bang_tour.yview
    )

    bang_tour.configure(
        yscrollcommand=scrollbar.set
    )

    scrollbar.pack(
        side="right",
        fill="y",
        padx=(0,15),
        pady=(0,20)
    )

    bang_tour.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(0,20)
    )

    bang_tour.bind(
        "<<TreeviewSelect>>",
        chon_du_lieu
    )

    hien_thi_tour()

# =========================================
# TEST
# =========================================

if __name__ == "__main__":

    app = ctk.CTk()
    app.withdraw()

    mo_quanly_tour()

    app.mainloop()