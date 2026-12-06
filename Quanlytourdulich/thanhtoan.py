import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from database import ket_noi
import pymysql

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

BG          = "#F1F5F9"
SIDEBAR     = "#0F2C59"
CARD        = "#FFFFFF"
PRIMARY     = "#2563EB"
PRIMARY_DK  = "#1D4ED8"
ACCENT      = "#3B82F6"
SOFT_BLUE   = "#EFF6FF"

SUCCESS     = "#059669"
SUCCESS_DK  = "#047857"
DANGER      = "#DC2626"
DANGER_DK   = "#B91C1C"
WARNING     = "#F59E0B"
WARNING_DK  = "#D97706"
PURPLE      = "#7C3AED"

TEXT        = "#0F172A"
TEXT_MUTED  = "#64748B"
BORDER      = "#E2E8F0"

FONT = "Segoe UI"

# =========================================
# GLOBAL
# =========================================

tree = None

entry_tenkhach = None
entry_tentour = None
entry_sotien = None
combo_pttt = None
entry_ngay = None
entry_timkiem = None

lbl_tong_tien = None
lbl_so_gd = None
lbl_tien_mat = None
lbl_ck = None


# =========================================
# HIỂN THỊ DỮ LIỆU
# =========================================

def hien_thi_du_lieu():

    for item in tree.get_children():
        tree.delete(item)

    try:
        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id,
                   ten_khach,
                   ten_tour,
                   so_tien,
                   phuong_thuc,
                   ngay_thanh_toan
            FROM thanhtoan
            ORDER BY id DESC
        """)

        data = cursor.fetchall()

        tong_tien = 0
        so_giao_dich = 0
        tien_mat = 0
        chuyen_khoan = 0

        for i, row in enumerate(data):

            tag = "even" if i % 2 == 0 else "odd"

            row_show = list(row)

            try:
                so_tien = int(row[3])
                tong_tien += so_tien

                row_show[3] = f"{so_tien:,} VNĐ".replace(",", ".")

            except:
                pass

            so_giao_dich += 1

            pt = str(row[4]).lower()

            if "mặt" in pt:
                tien_mat += 1

            elif "khoản" in pt or "momo" in pt:
                chuyen_khoan += 1

            tree.insert(
                "",
                "end",
                values=row_show,
                tags=(tag,)
            )

        conn.close()

        cap_nhat_thong_ke(
            tong_tien,
            so_giao_dich,
            tien_mat,
            chuyen_khoan
        )

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


# =========================================
# CẬP NHẬT THỐNG KÊ
# =========================================

def cap_nhat_thong_ke(tong, so_gd, tm, ck):

    lbl_tong_tien.configure(
        text=f"{tong:,} ₫".replace(",", ".")
    )

    lbl_so_gd.configure(
        text=str(so_gd)
    )

    lbl_tien_mat.configure(
        text=str(tm)
    )

    lbl_ck.configure(
        text=str(ck)
    )


# =========================================
# CLEAR FORM
# =========================================

def clear_form():

    entry_tenkhach.delete(0, tk.END)

    entry_tentour.delete(0, tk.END)

    entry_sotien.delete(0, tk.END)

    combo_pttt.set("Chọn phương thức")

    entry_ngay.delete(0, tk.END)


# =========================================
# THÊM THANH TOÁN
# =========================================

def them_thanh_toan():

    ten_khach = entry_tenkhach.get().strip()
    ten_tour = entry_tentour.get().strip()
    so_tien = entry_sotien.get().strip()
    phuong_thuc = combo_pttt.get().strip()
    ngay = entry_ngay.get().strip()

    if ten_khach == "":
        messagebox.showwarning(
            "Thông Báo",
            "Vui lòng nhập tên khách!"
        )
        return

    if phuong_thuc == "Chọn phương thức":
        messagebox.showwarning(
            "Thông Báo",
            "Vui lòng chọn phương thức thanh toán!"
        )
        return

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            INSERT INTO thanhtoan
            (
                ten_khach,
                ten_tour,
                so_tien,
                phuong_thuc,
                ngay_thanh_toan
            )

            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (

            ten_khach,
            ten_tour,
            so_tien,
            phuong_thuc,
            ngay

        ))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Thêm thanh toán thành công!"
        )

        clear_form()
        hien_thi_du_lieu()

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


# =========================================
# SỬA THANH TOÁN
# =========================================

def sua_thanh_toan():

    selected = tree.focus()

    if not selected:
        messagebox.showwarning(
            "Thông Báo",
            "Vui lòng chọn dữ liệu!"
        )
        return

    data = tree.item(selected)["values"]

    ma = data[0]

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            UPDATE thanhtoan
            SET

                ten_khach=%s,
                ten_tour=%s,
                so_tien=%s,
                phuong_thuc=%s,
                ngay_thanh_toan=%s

            WHERE id=%s
        """

        cursor.execute(sql, (

            entry_tenkhach.get(),
            entry_tentour.get(),
            entry_sotien.get(),
            combo_pttt.get(),
            entry_ngay.get(),
            ma

        ))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Cập nhật thành công!"
        )

        clear_form()
        hien_thi_du_lieu()

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


# =========================================
# XÓA THANH TOÁN
# =========================================

def xoa_thanh_toan():

    selected = tree.focus()

    if not selected:
        messagebox.showwarning(
            "Thông Báo",
            "Vui lòng chọn dữ liệu!"
        )
        return

    xac_nhan = messagebox.askyesno(
        "Xác Nhận",
        "Bạn có chắc muốn xóa giao dịch này?"
    )

    if not xac_nhan:
        return

    data = tree.item(selected)["values"]

    ma = data[0]

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM thanhtoan WHERE id=%s",
            (ma,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Xóa thành công!"
        )

        clear_form()
        hien_thi_du_lieu()

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


# =========================================
# CHỌN DÒNG
# =========================================

def chon_dong(event):

    selected = tree.focus()

    if not selected:
        return

    data = tree.item(selected)["values"]

    clear_form()

    entry_tenkhach.insert(0, data[1])

    entry_tentour.insert(0, data[2])

    so_tien = str(data[3])

    so_tien = so_tien.replace(" VNĐ", "")
    so_tien = so_tien.replace(".", "")

    entry_sotien.insert(0, so_tien)

    combo_pttt.set(data[4])

    entry_ngay.insert(0, data[5])


# =========================================
# TÌM KIẾM
# =========================================

def tim_kiem(event=None):

    tukhoa = entry_timkiem.get().strip()

    for item in tree.get_children():
        tree.delete(item)

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            SELECT *
            FROM thanhtoan

            WHERE ten_khach LIKE %s
               OR ten_tour LIKE %s

            ORDER BY id DESC
        """

        cursor.execute(sql, (

            "%" + tukhoa + "%",
            "%" + tukhoa + "%"

        ))

        data = cursor.fetchall()

        for i, row in enumerate(data):

            tag = "even" if i % 2 == 0 else "odd"

            row_show = list(row)

            try:
                row_show[3] = f"{int(row[3]):,} VNĐ".replace(",", ".")
            except:
                pass

            tree.insert(
                "",
                "end",
                values=row_show,
                tags=(tag,)
            )

        conn.close()

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


# =========================================
# HELPER INPUT
# =========================================

def tao_input(parent, label_text, row, col):

    wrap = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )

    wrap.grid(
        row=row,
        column=col,
        padx=12,
        pady=8,
        sticky="ew"
    )

    ctk.CTkLabel(
        wrap,
        text=label_text,
        font=(FONT, 12, "bold"),
        text_color=TEXT,
        anchor="w"
    ).pack(
        fill="x",
        pady=(0, 6)
    )

    entry = ctk.CTkEntry(
        wrap,
        height=42,
        corner_radius=10,
        border_width=1,
        border_color=BORDER,
        fg_color=CARD,
        text_color=TEXT,
        font=(FONT, 12)
    )

    entry.pack(fill="x")

    return entry


# =========================================
# HELPER BUTTON
# =========================================

def tao_button(parent, text, color, hover, command, width=140):

    return ctk.CTkButton(

        parent,
        text=text,
        command=command,

        fg_color=color,
        hover_color=hover,

        text_color="white",

        font=(FONT, 13, "bold"),

        corner_radius=10,

        height=44,
        width=width,

        cursor="hand2"
    )


# =========================================
# HELPER STAT CARD
# =========================================

def tao_stat_card(parent, title, value, icon, color):

    card = ctk.CTkFrame(

        parent,

        fg_color=CARD,

        corner_radius=14,

        border_width=1,
        border_color=BORDER,

        height=110

    )

    card.pack(
        side="left",
        padx=8,
        fill="x",
        expand=True
    )

    card.pack_propagate(False)

    bar = ctk.CTkFrame(
        card,
        fg_color=color,
        width=5,
        corner_radius=0
    )

    bar.pack(
        side="left",
        fill="y"
    )

    inner = ctk.CTkFrame(
        card,
        fg_color=CARD
    )

    inner.pack(
        side="left",
        fill="both",
        expand=True,
        padx=16,
        pady=14
    )

    top = ctk.CTkFrame(
        inner,
        fg_color=CARD
    )

    top.pack(fill="x")

    ctk.CTkLabel(
        top,
        text=title,
        font=(FONT, 11, "bold"),
        text_color=TEXT_MUTED
    ).pack(side="left")

    ctk.CTkLabel(
        top,
        text=icon,
        font=(FONT, 18),
        text_color=color
    ).pack(side="right")

    value_lbl = ctk.CTkLabel(
        inner,
        text=value,
        font=(FONT, 22, "bold"),
        text_color=TEXT,
        anchor="w"
    )

    value_lbl.pack(
        anchor="w",
        pady=(8, 0)
    )

    return value_lbl


# =========================================
# GIAO DIỆN CHÍNH
# =========================================

def mo_thanh_toan():

    global tree

    global entry_tenkhach
    global entry_tentour
    global entry_sotien
    global combo_pttt
    global entry_ngay
    global entry_timkiem

    global lbl_tong_tien
    global lbl_so_gd
    global lbl_tien_mat
    global lbl_ck

    root = ctk.CTkToplevel()

    root.title("Quản Lý Thanh Toán")

    root.geometry("1450x880")

    root.configure(
        fg_color=BG
    )

    root.minsize(1200, 780)

    # =====================================
    # HEADER
    # =====================================

    header = ctk.CTkFrame(

        root,

        height=110,

        corner_radius=0,

        fg_color=SIDEBAR

    )

    header.pack(fill="x")

    header.pack_propagate(False)

    header_inner = ctk.CTkFrame(
        header,
        fg_color="transparent"
    )

    header_inner.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=20
    )

    left_box = ctk.CTkFrame(
        header_inner,
        fg_color="transparent"
    )

    left_box.pack(
        side="left",
        fill="y"
    )

    ctk.CTkLabel(

        left_box,

        text="💳  QUẢN LÝ THANH TOÁN",

        font=(FONT, 22, "bold"),

        text_color="white"

    ).pack(anchor="w")

    ctk.CTkLabel(

        left_box,

        text="Theo dõi và quản lý các giao dịch thanh toán tour",

        font=(FONT, 11),

        text_color="#94A3B8"

    ).pack(
        anchor="w",
        pady=(4, 0)
    )

    # =====================================
    # MAIN
    # =====================================

    main = ctk.CTkFrame(
        root,
        fg_color=BG
    )

    main.pack(
        fill="both",
        expand=True,
        padx=24,
        pady=20
    )

    # =====================================
    # STATS CARD
    # =====================================

    stats_row = ctk.CTkFrame(
        main,
        fg_color=BG
    )

    stats_row.pack(
        fill="x",
        pady=(0, 16)
    )

    lbl_tong_tien = tao_stat_card(
        stats_row,
        "TỔNG DOANH THU",
        "0 ₫",
        "₫",
        PRIMARY
    )

    lbl_so_gd = tao_stat_card(
        stats_row,
        "TỔNG GIAO DỊCH",
        "0",
        "▤",
        SUCCESS
    )

    lbl_tien_mat = tao_stat_card(
        stats_row,
        "TIỀN MẶT",
        "0",
        "◉",
        WARNING
    )

    lbl_ck = tao_stat_card(
        stats_row,
        "CHUYỂN KHOẢN / MOMO",
        "0",
        "⇄",
        PURPLE
    )

    # =====================================
    # FORM CARD
    # =====================================

    form_card = ctk.CTkFrame(

        main,

        fg_color=CARD,

        corner_radius=16,

        border_width=1,

        border_color=BORDER

    )

    form_card.pack(
        fill="x",
        pady=(8, 14)
    )

    form_header = ctk.CTkFrame(
        form_card,
        fg_color="transparent"
    )

    form_header.pack(
        fill="x",
        padx=24,
        pady=(18, 4)
    )

    ctk.CTkLabel(

        form_header,

        text="◆  Thông Tin Thanh Toán",

        font=(FONT, 15, "bold"),

        text_color=PRIMARY

    ).pack(side="left")

    ctk.CTkLabel(

        form_header,

        text="Điền đầy đủ thông tin để tạo giao dịch mới",

        font=(FONT, 11),

        text_color=TEXT_MUTED

    ).pack(
        side="left",
        padx=12
    )

    inputs = ctk.CTkFrame(
        form_card,
        fg_color=CARD
    )

    inputs.pack(
        fill="x",
        padx=14,
        pady=(4, 6)
    )

    for i in range(3):
        inputs.grid_columnconfigure(i, weight=1)

    entry_tenkhach = tao_input(
        inputs,
        "Tên Khách Hàng",
        0,
        0
    )

    entry_tentour = tao_input(
        inputs,
        "Tên Tour",
        0,
        1
    )

    entry_sotien = tao_input(
        inputs,
        "Số Tiền (VNĐ)",
        0,
        2
    )

    # =====================================
    # COMBOBOX
    # =====================================

    pttt_wrap = ctk.CTkFrame(
        inputs,
        fg_color="transparent"
    )

    pttt_wrap.grid(
        row=1,
        column=0,
        padx=12,
        pady=8,
        sticky="ew"
    )

    ctk.CTkLabel(

        pttt_wrap,

        text="Phương Thức",

        font=(FONT, 12, "bold"),

        text_color=TEXT,

        anchor="w"

    ).pack(
        fill="x",
        pady=(0, 6)
    )

    combo_pttt = ctk.CTkOptionMenu(

        pttt_wrap,

        values=[
            "Tiền Mặt",
            "Chuyển Khoản",
            "Momo"
        ],

        fg_color=CARD,

        button_color=PRIMARY,

        button_hover_color=PRIMARY_DK,

        text_color=TEXT,

        font=(FONT, 12),

        corner_radius=10,

        height=42

    )

    combo_pttt.pack(fill="x")

    combo_pttt.set("Chọn phương thức")

    entry_ngay = tao_input(
        inputs,
        "Ngày Thanh Toán (YYYY-MM-DD)",
        1,
        1
    )

    # =====================================
    # BUTTONS
    # =====================================

    btn_row = ctk.CTkFrame(
        form_card,
        fg_color=CARD
    )

    btn_row.pack(
        fill="x",
        padx=24,
        pady=(8, 18)
    )

    tao_button(

        btn_row,

        "＋  Thêm Mới",

        SUCCESS,

        SUCCESS_DK,

        them_thanh_toan

    ).pack(side="left", padx=4)

    tao_button(

        btn_row,

        "✎  Cập Nhật",

        PRIMARY,

        PRIMARY_DK,

        sua_thanh_toan

    ).pack(side="left", padx=4)

    tao_button(

        btn_row,

        "🗑  Xóa",

        DANGER,

        DANGER_DK,

        xoa_thanh_toan

    ).pack(side="left", padx=4)

    tao_button(

        btn_row,

        "⟳  Làm Mới",

        WARNING,

        WARNING_DK,

        clear_form,

        width=130

    ).pack(side="left", padx=4)

    # =====================================
    # TABLE CARD
    # =====================================

    table_card = ctk.CTkFrame(

        main,

        fg_color=CARD,

        corner_radius=16,

        border_width=1,

        border_color=BORDER

    )

    table_card.pack(
        fill="both",
        expand=True
    )

    search_bar = ctk.CTkFrame(
        table_card,
        fg_color=CARD
    )

    search_bar.pack(
        fill="x",
        padx=24,
        pady=(18, 12)
    )

    ctk.CTkLabel(

        search_bar,

        text="📋  Lịch Sử Giao Dịch",

        font=(FONT, 15, "bold"),

        text_color=TEXT

    ).pack(side="left")

    search_wrap = ctk.CTkFrame(
        search_bar,
        fg_color=CARD
    )

    search_wrap.pack(side="right")

    entry_timkiem = ctk.CTkEntry(

        search_wrap,

        placeholder_text="🔍  Tìm theo tên khách hoặc tên tour...",

        width=320,

        height=40,

        corner_radius=10,

        border_width=1,

        border_color=BORDER,

        fg_color=SOFT_BLUE,

        font=(FONT, 12)

    )

    entry_timkiem.pack(
        side="left",
        padx=(0, 8)
    )

    entry_timkiem.bind(
        "<KeyRelease>",
        tim_kiem
    )

    tao_button(

        search_wrap,

        "Tìm Kiếm",

        PRIMARY,

        PRIMARY_DK,

        tim_kiem,

        width=110

    ).pack(side="left")

    ctk.CTkFrame(
        table_card,
        height=1,
        fg_color=BORDER
    ).pack(
        fill="x",
        padx=24
    )

    # =====================================
    # TABLE
    # =====================================

    table_area = ctk.CTkFrame(
        table_card,
        fg_color=CARD
    )

    table_area.pack(
        fill="both",
        expand=True,
        padx=24,
        pady=(12, 20)
    )

    style = ttk.Style()

    style.theme_use("clam")

    style.configure(

        "Pay.Treeview",

        rowheight=44,

        font=(FONT, 11),

        background=CARD,

        fieldbackground=CARD,

        foreground=TEXT,

        borderwidth=0

    )

    style.configure(

        "Pay.Treeview.Heading",

        background=PRIMARY,

        foreground="white",

        font=(FONT, 11, "bold"),

        relief="flat",

        padding=10

    )

    style.map(
        "Pay.Treeview.Heading",
        background=[("active", PRIMARY_DK)]
    )

    style.map(

        "Pay.Treeview",

        background=[("selected", ACCENT)],

        foreground=[("selected", "white")]

    )

    columns = (

        "Mã",
        "Tên Khách",
        "Tên Tour",
        "Số Tiền",
        "Phương Thức",
        "Ngày Thanh Toán"

    )

    widths = (
        70,
        220,
        240,
        180,
        180,
        200
    )

    tree_wrap = tk.Frame(
        table_area,
        bg=CARD,
        bd=0,
        highlightthickness=0
    )

    tree_wrap.pack(
        fill="both",
        expand=True
    )

    tree = ttk.Treeview(

        tree_wrap,

        columns=columns,

        show="headings",

        style="Pay.Treeview"

    )

    for col, w in zip(columns, widths):

        tree.heading(col, text=col)

        anchor = "w" if col in ("Tên Khách", "Tên Tour") else "center"

        tree.column(
            col,
            width=w,
            anchor=anchor
        )

    tree.tag_configure(
        "odd",
        background="#F8FAFC"
    )

    tree.tag_configure(
        "even",
        background="#FFFFFF"
    )

    vsb = ttk.Scrollbar(
        tree_wrap,
        orient="vertical",
        command=tree.yview
    )

    tree.configure(
        yscrollcommand=vsb.set
    )

    vsb.pack(
        side="right",
        fill="y"
    )

    tree.pack(
        side="left",
        fill="both",
        expand=True
    )

    tree.bind(
        "<<TreeviewSelect>>",
        chon_dong
    )

    hien_thi_du_lieu()


# =========================================
# TEST
# =========================================

if __name__ == "__main__":

    root_hidden = ctk.CTk()

    root_hidden.withdraw()

    mo_thanh_toan()

    root_hidden.mainloop()