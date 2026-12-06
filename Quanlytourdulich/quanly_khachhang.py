import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
import pymysql
from database import ket_noi


# =========================================
# THEME — Xanh dương / Trắng
# =========================================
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
TEAL        = "#0D9488"

TEXT        = "#0F172A"
TEXT_MUTED  = "#64748B"
BORDER      = "#E2E8F0"

FONT = "Segoe UI"


# =========================================
# CRUD
# =========================================
def hien_thi_khachhang():
    for item in bang_khachhang.get_children():
        bang_khachhang.delete(item)

    try:
        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT ma_kh, ho_ten, so_dien_thoai, email, dia_chi
            FROM khachhang
            ORDER BY ma_kh DESC
        """)

        ds = cursor.fetchall()

        co_email = 0
        co_sdt = 0

        for i, row in enumerate(ds):
            tag = "even" if i % 2 == 0 else "odd"

            bang_khachhang.insert(
                "",
                "end",
                values=row,
                tags=(tag,)
            )

            if len(row) > 3 and row[3]:
                if str(row[3]).strip() != "":
                    co_email += 1

            if len(row) > 2 and row[2]:
                if str(row[2]).strip() != "":
                    co_sdt += 1

        conn.close()

        cap_nhat_thong_ke(
            len(ds),
            co_email,
            co_sdt
        )

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


def cap_nhat_thong_ke(tong, email, sdt):
    lbl_tong_kh.configure(text=str(tong))
    lbl_co_email.configure(text=str(email))
    lbl_co_sdt.configure(text=str(sdt))

    # giả lập khách mới gần đây
    lbl_moi.configure(text=str(min(tong, 5)))


def them_khachhang():
    ten = entry_ten.get().strip()
    sdt = entry_sdt.get().strip()
    email = entry_email.get().strip()
    diachi = entry_diachi.get().strip()

    if ten == "" or sdt == "":
        messagebox.showwarning(
            "Thông Báo",
            "Vui lòng nhập đầy đủ Họ Tên và Số Điện Thoại!"
        )
        return

    try:
        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            INSERT INTO khachhang
            (ho_ten, so_dien_thoai, email, dia_chi)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (
            ten,
            sdt,
            email,
            diachi
        ))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Thêm khách hàng thành công!"
        )

        hien_thi_khachhang()
        lam_moi()

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


def capnhat_khachhang():
    chon = bang_khachhang.focus()

    if not chon:
        messagebox.showwarning(
            "Thông Báo",
            "Vui lòng chọn khách hàng!"
        )
        return

    du_lieu = bang_khachhang.item(chon)["values"]
    ma_kh = du_lieu[0]

    try:
        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            UPDATE khachhang
            SET
                ho_ten=%s,
                so_dien_thoai=%s,
                email=%s,
                dia_chi=%s
            WHERE ma_kh=%s
        """

        cursor.execute(sql, (
            entry_ten.get().strip(),
            entry_sdt.get().strip(),
            entry_email.get().strip(),
            entry_diachi.get().strip(),
            ma_kh
        ))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Cập nhật khách hàng thành công!"
        )

        hien_thi_khachhang()
        lam_moi()

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


def xoa_khachhang():
    chon = bang_khachhang.focus()

    if not chon:
        messagebox.showwarning(
            "Thông Báo",
            "Vui lòng chọn khách hàng!"
        )
        return

    if not messagebox.askyesno(
        "Xác Nhận",
        "Bạn có chắc muốn xóa khách hàng này?"
    ):
        return

    du_lieu = bang_khachhang.item(chon)["values"]
    ma_kh = du_lieu[0]

    try:
        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM khachhang WHERE ma_kh=%s",
            (ma_kh,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thông Báo",
            "Đã xóa khách hàng!"
        )

        hien_thi_khachhang()
        lam_moi()

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


def tim_kiem_khachhang(event=None):
    tukhoa = entry_timkiem.get().strip()

    for item in bang_khachhang.get_children():
        bang_khachhang.delete(item)

    try:
        conn = ket_noi()
        cursor = conn.cursor()

        sql = """
            SELECT ma_kh, ho_ten, so_dien_thoai, email, dia_chi
            FROM khachhang
            WHERE ho_ten LIKE %s
               OR so_dien_thoai LIKE %s
               OR email LIKE %s
            ORDER BY ma_kh DESC
        """

        cursor.execute(sql, (
            "%" + tukhoa + "%",
            "%" + tukhoa + "%",
            "%" + tukhoa + "%"
        ))

        ds = cursor.fetchall()

        for i, row in enumerate(ds):
            tag = "even" if i % 2 == 0 else "odd"

            bang_khachhang.insert(
                "",
                "end",
                values=row,
                tags=(tag,)
            )

        conn.close()

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


def chon_du_lieu(event):
    chon = bang_khachhang.focus()

    if not chon:
        return

    values = bang_khachhang.item(chon)["values"]

    lam_moi()

    if len(values) > 1:
        entry_ten.insert(0, values[1])

    if len(values) > 2:
        entry_sdt.insert(0, values[2])

    if len(values) > 3:
        entry_email.insert(0, values[3])

    if len(values) > 4:
        entry_diachi.insert(0, values[4])


def lam_moi():
    entry_ten.delete(0, tk.END)
    entry_sdt.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_diachi.delete(0, tk.END)


# =========================================
# Helpers UI
# =========================================
def tao_input(parent, label_text, row, col, icon=""):
    wrap = ctk.CTkFrame(parent, fg_color="transparent")

    wrap.grid(
        row=row,
        column=col,
        padx=12,
        pady=8,
        sticky="ew"
    )

    lbl_text = f"{icon}  {label_text}" if icon else label_text

    ctk.CTkLabel(
        wrap,
        text=lbl_text,
        font=(FONT, 12, "bold"),
        text_color=TEXT,
        anchor="w",
    ).pack(fill="x", pady=(0, 6))

    entry = ctk.CTkEntry(
        wrap,
        height=42,
        corner_radius=10,
        border_width=1,
        border_color=BORDER,
        fg_color=CARD,
        text_color=TEXT,
        font=(FONT, 12),
    )

    entry.pack(fill="x")

    return entry


def tao_stat_card(parent, title, value, icon, color):
    card = ctk.CTkFrame(
        parent,
        fg_color=CARD,
        corner_radius=14,
        border_width=1,
        border_color=BORDER,
        height=110,
    )

    card.pack(
        side="left",
        padx=8,
        fill="x",
        expand=True
    )

    card.pack_propagate(False)

    # Thanh màu bên trái
    bar = ctk.CTkFrame(
        card,
        fg_color=color,
        width=5,
        corner_radius=0
    )

    bar.pack(side="left", fill="y")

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

    top = ctk.CTkFrame(inner, fg_color=CARD)
    top.pack(fill="x")

    ctk.CTkLabel(
        top,
        text=title,
        font=(FONT, 11, "bold"),
        text_color=TEXT_MUTED,
    ).pack(side="left")

    ctk.CTkLabel(
        top,
        text=icon,
        font=(FONT, 18),
        text_color=color,
    ).pack(side="right")

    value_lbl = ctk.CTkLabel(
        inner,
        text=value,
        font=(FONT, 24, "bold"),
        text_color=TEXT,
        anchor="w",
    )

    value_lbl.pack(anchor="w", pady=(6, 0))

    return value_lbl


def tao_button(parent, text, color, hover, command, width=150):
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
        cursor="hand2",
    )


# =========================================
# GIAO DIỆN
# =========================================
def mo_quanly_khachhang():

    global entry_ten
    global entry_sdt
    global entry_email
    global entry_diachi

    global bang_khachhang
    global entry_timkiem

    global lbl_tong_kh
    global lbl_co_email
    global lbl_co_sdt
    global lbl_moi

    root = ctk.CTkToplevel()

    root.title("Quản Lý Khách Hàng")
    root.geometry("1450x880")
    root.configure(fg_color=BG)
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

    left_box.pack(side="left", fill="y")

    ctk.CTkLabel(
        left_box,
        text="👥  QUẢN LÝ KHÁCH HÀNG",
        font=(FONT, 22, "bold"),
        text_color="white",
    ).pack(anchor="w")

    ctk.CTkLabel(
        left_box,
        text="Lưu trữ và chăm sóc thông tin khách hàng",
        font=(FONT, 11),
        text_color="#94A3B8",
    ).pack(anchor="w", pady=(4, 0))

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
    # STATS
    # =====================================
    stats_row = ctk.CTkFrame(
        main,
        fg_color=BG
    )

    stats_row.pack(fill="x", pady=(0, 16))

    lbl_tong_kh = tao_stat_card(
        stats_row,
        "TỔNG KHÁCH HÀNG",
        "0",
        "👥",
        PRIMARY
    )

    lbl_co_email = tao_stat_card(
        stats_row,
        "CÓ EMAIL",
        "0",
        "✉",
        SUCCESS
    )

    lbl_co_sdt = tao_stat_card(
        stats_row,
        "CÓ SỐ ĐIỆN THOẠI",
        "0",
        "📞",
        PURPLE
    )

    lbl_moi = tao_stat_card(
        stats_row,
        "KHÁCH MỚI GẦN ĐÂY",
        "0",
        "✨",
        TEAL
    )

    # =====================================
    # FORM CARD
    # =====================================
    form_card = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER,
    )

    form_card.pack(fill="x", pady=(8, 14))

    fh = ctk.CTkFrame(
        form_card,
        fg_color="transparent"
    )

    fh.pack(fill="x", padx=24, pady=(18, 4))

    ctk.CTkLabel(
        fh,
        text="◆  Thông Tin Khách Hàng",
        font=(FONT, 15, "bold"),
        text_color=PRIMARY,
    ).pack(side="left")

    ctk.CTkLabel(
        fh,
        text="Điền thông tin để thêm hoặc cập nhật khách hàng",
        font=(FONT, 11),
        text_color=TEXT_MUTED,
    ).pack(side="left", padx=12)

    inputs = ctk.CTkFrame(
        form_card,
        fg_color=CARD
    )

    inputs.pack(fill="x", padx=14, pady=(4, 6))

    inputs.grid_columnconfigure(0, weight=1)
    inputs.grid_columnconfigure(1, weight=1)

    entry_ten = tao_input(
        inputs,
        "Họ Và Tên",
        0,
        0,
        icon="👤"
    )

    entry_sdt = tao_input(
        inputs,
        "Số Điện Thoại",
        0,
        1,
        icon="📱"
    )

    entry_email = tao_input(
        inputs,
        "Email",
        1,
        0,
        icon="✉"
    )

    entry_diachi = tao_input(
        inputs,
        "Địa Chỉ",
        1,
        1,
        icon="📍"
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
        "＋  Thêm Khách",
        SUCCESS,
        SUCCESS_DK,
        them_khachhang
    ).pack(side="left", padx=4)

    tao_button(
        btn_row,
        "✎  Cập Nhật",
        PRIMARY,
        PRIMARY_DK,
        capnhat_khachhang
    ).pack(side="left", padx=4)

    tao_button(
        btn_row,
        "🗑  Xóa",
        DANGER,
        DANGER_DK,
        xoa_khachhang
    ).pack(side="left", padx=4)

    tao_button(
        btn_row,
        "⟳  Làm Mới",
        WARNING,
        WARNING_DK,
        lam_moi,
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
        border_color=BORDER,
    )

    table_card.pack(
        fill="both",
        expand=True,
        pady=(0, 6)
    )

    # Search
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
        text="📋  Danh Sách Khách Hàng",
        font=(FONT, 15, "bold"),
        text_color=TEXT,
    ).pack(side="left")

    search_wrap = ctk.CTkFrame(
        search_bar,
        fg_color=CARD
    )

    search_wrap.pack(side="right")

    entry_timkiem = ctk.CTkEntry(
        search_wrap,
        placeholder_text="🔍  Tìm theo tên, SĐT hoặc email...",
        width=340,
        height=40,
        corner_radius=10,
        border_width=1,
        border_color=BORDER,
        fg_color=SOFT_BLUE,
        font=(FONT, 12),
    )

    entry_timkiem.pack(side="left", padx=(0, 8))

    entry_timkiem.bind(
        "<KeyRelease>",
        tim_kiem_khachhang
    )

    tao_button(
        search_wrap,
        "Tìm Kiếm",
        PRIMARY,
        PRIMARY_DK,
        tim_kiem_khachhang,
        width=110
    ).pack(side="left")

    # Divider
    ctk.CTkFrame(
        table_card,
        height=1,
        fg_color=BORDER
    ).pack(fill="x", padx=24)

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
        "KH.Treeview",
        rowheight=44,
        font=(FONT, 11),
        background=CARD,
        fieldbackground=CARD,
        foreground=TEXT,
        borderwidth=0,
    )

    style.configure(
        "KH.Treeview.Heading",
        background=PRIMARY,
        foreground="white",
        font=(FONT, 11, "bold"),
        relief="flat",
        padding=10,
    )

    style.map(
        "KH.Treeview.Heading",
        background=[("active", PRIMARY_DK)]
    )

    style.map(
        "KH.Treeview",
        background=[("selected", ACCENT)],
        foreground=[("selected", "white")],
    )

    cot = (
        "Mã KH",
        "Họ Tên",
        "Số Điện Thoại",
        "Email",
        "Địa Chỉ"
    )

    widths = (
        90,
        240,
        180,
        260,
        300
    )

    tree_wrap = tk.Frame(
        table_area,
        bg=CARD,
        bd=0,
        highlightthickness=0
    )

    tree_wrap.pack(fill="both", expand=True)

    bang_khachhang = ttk.Treeview(
        tree_wrap,
        columns=cot,
        show="headings",
        style="KH.Treeview",
    )

    for c, w in zip(cot, widths):

        bang_khachhang.heading(c, text=c)

        anchor = "w" if c in (
            "Họ Tên",
            "Email",
            "Địa Chỉ"
        ) else "center"

        bang_khachhang.column(
            c,
            width=w,
            anchor=anchor
        )

    bang_khachhang.tag_configure(
        "odd",
        background="#F8FAFC"
    )

    bang_khachhang.tag_configure(
        "even",
        background="#FFFFFF"
    )

    vsb = ttk.Scrollbar(
        tree_wrap,
        orient="vertical",
        command=bang_khachhang.yview
    )

    bang_khachhang.configure(
        yscrollcommand=vsb.set
    )

    vsb.pack(side="right", fill="y")

    bang_khachhang.pack(
        side="left",
        fill="both",
        expand=True
    )

    bang_khachhang.bind(
        "<<TreeviewSelect>>",
        chon_du_lieu
    )

    hien_thi_khachhang()


# =========================================
# TEST RIÊNG
# =========================================
if __name__ == "__main__":

    root_hidden = ctk.CTk()
    root_hidden.withdraw()

    mo_quanly_khachhang()

    root_hidden.mainloop()