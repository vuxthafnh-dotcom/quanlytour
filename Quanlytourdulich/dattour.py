import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

import customtkinter as ctk
from database import ket_noi


# =========================================================
# THEME
# =========================================================
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

BG = "#F1F5F9"
CARD = "#FFFFFF"

PRIMARY = "#2563EB"
PRIMARY_DK = "#1D4ED8"

SUCCESS = "#059669"
SUCCESS_DK = "#047857"

WARNING = "#F59E0B"
WARNING_DK = "#D97706"

ACCENT = "#3B82F6"
PINK = "#DB2777"

TEXT = "#0F172A"
TEXT_MUTED = "#64748B"

FONT = "Segoe UI"


# =========================================================
# STATE
# =========================================================
state = {
    "khachhang": {},
    "tours": {}
}


# =========================================================
# LOAD KHÁCH HÀNG
# =========================================================
def load_khachhang():

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, ho_ten
            FROM khachhang
            ORDER BY id DESC
        """)

        ds = cursor.fetchall()

        conn.close()

        state["khachhang"].clear()

        labels = []

        for row in ds:

            ma_kh = row[0]
            ho_ten = row[1]

            label = f"KH{ma_kh:03d} - {ho_ten}"

            labels.append(label)

            state["khachhang"][label] = ma_kh

        combo_khachhang.configure(values=labels)

        if labels:
            combo_khachhang.set(labels[0])

    except Exception as e:

        messagebox.showerror(
            "Lỗi khách hàng",
            str(e)
        )


# =========================================================
# LOAD TOUR
# =========================================================
def load_tour():

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, ten_tour, gia_tour
            FROM tours
            ORDER BY id DESC
        """)

        ds = cursor.fetchall()

        conn.close()

        state["tours"].clear()

        labels = []

        for row in ds:

            ma_tour = row[0]
            ten_tour = row[1]

            try:
                gia_tour = float(row[2] or 0)
            except:
                gia_tour = 0

            gia_format = (
                f"{int(gia_tour):,}"
                .replace(",", ".")
            )

            label = f"{ten_tour} - {gia_format} ₫"

            labels.append(label)

            state["tours"][label] = {
                "ma_tour": ma_tour,
                "gia_tour": gia_tour
            }

        combo_tour.configure(values=labels)

        if labels:
            combo_tour.set(labels[0])

    except Exception as e:

        messagebox.showerror(
            "Lỗi tour",
            str(e)
        )


# =========================================================
# HIỂN THỊ ĐẶT TOUR
# =========================================================
def hien_thi_dattour():

    for item in bang_dattour.get_children():
        bang_dattour.delete(item)

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                ma_dat,
                ma_kh,
                ma_tour,
                ngay_dat,
                so_luong,
                tong_tien
            FROM dattour
            ORDER BY ma_dat DESC
        """)

        ds = cursor.fetchall()

        conn.close()

        tong_doanhthu = 0

        for i, row in enumerate(ds):

            row = list(row)

            try:

                tong_doanhthu += float(row[5] or 0)

                row[5] = (
                    f"{int(float(row[5])):,} ₫"
                    .replace(",", ".")
                )

            except:
                pass

            tag = "even" if i % 2 == 0 else "odd"

            bang_dattour.insert(
                "",
                "end",
                values=row,
                tags=(tag,)
            )

        lbl_tong.configure(
            text=str(len(ds))
        )

        lbl_doanhthu.configure(
            text=f"{int(tong_doanhthu):,} ₫"
            .replace(",", ".")
        )

    except Exception as e:

        messagebox.showerror(
            "Lỗi",
            str(e)
        )


# =========================================================
# TÍNH TIỀN
# =========================================================
def tinh_tien(event=None):

    tour_label = combo_tour.get()

    if tour_label not in state["tours"]:

        label_tongtien.configure(
            text="0 ₫"
        )

        return

    try:

        so_luong = int(
            entry_soluong.get()
        )

    except:

        so_luong = 0

    gia_tour = (
        state["tours"][tour_label]["gia_tour"]
    )

    tong = gia_tour * so_luong

    tong_format = (
        f"{int(tong):,}"
        .replace(",", ".")
    )

    label_tongtien.configure(
        text=f"{tong_format} ₫"
    )


# =========================================================
# ĐẶT TOUR
# =========================================================
def dat_tour():

    kh_label = combo_khachhang.get()
    tour_label = combo_tour.get()

    if kh_label not in state["khachhang"]:

        messagebox.showerror(
            "Lỗi",
            "Vui lòng chọn khách hàng!"
        )

        return

    if tour_label not in state["tours"]:

        messagebox.showerror(
            "Lỗi",
            "Vui lòng chọn tour!"
        )

        return

    try:

        so_luong = int(
            entry_soluong.get()
        )

        if so_luong <= 0:
            raise ValueError

    except:

        messagebox.showerror(
            "Lỗi",
            "Số lượng phải lớn hơn 0!"
        )

        return

    ma_kh = (
        state["khachhang"][kh_label]
    )

    ma_tour = (
        state["tours"][tour_label]["ma_tour"]
    )

    gia_tour = (
        state["tours"][tour_label]["gia_tour"]
    )

    tong_tien = gia_tour * so_luong

    ngay_dat = datetime.now().strftime(
        "%Y-%m-%d"
    )

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO dattour
            (
                ma_kh,
                ma_tour,
                ngay_dat,
                so_luong,
                tong_tien
            )

            VALUES
            (
                %s,
                %s,
                %s,
                %s,
                %s
            )
        """, (

            ma_kh,
            ma_tour,
            ngay_dat,
            so_luong,
            tong_tien

        ))

        conn.commit()
        conn.close()

        tong_format = (
            f"{int(tong_tien):,}"
            .replace(",", ".")
        )

        messagebox.showinfo(
            "Thành Công",
            f"Đặt tour thành công!\n\n"
            f"Tổng tiền: {tong_format} ₫"
        )

        hien_thi_dattour()
        lam_moi_form()

    except Exception as e:

        messagebox.showerror(
            "Lỗi database",
            str(e)
        )


# =========================================================
# LÀM MỚI FORM
# =========================================================
def lam_moi_form():

    if combo_khachhang.cget("values"):

        combo_khachhang.set(
            combo_khachhang.cget("values")[0]
        )

    if combo_tour.cget("values"):

        combo_tour.set(
            combo_tour.cget("values")[0]
        )

    entry_soluong.delete(
        0,
        tk.END
    )

    entry_soluong.insert(
        0,
        "1"
    )

    tinh_tien()


# =========================================================
# TẠO BUTTON
# =========================================================
def tao_button(
    parent,
    text,
    color,
    hover,
    command
):

    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=color,
        hover_color=hover,
        text_color="white",
        font=(FONT, 12, "bold"),
        height=42,
        corner_radius=10
    )


# =========================================================
# GIAO DIỆN
# =========================================================
def mo_dattour():

    global combo_khachhang
    global combo_tour
    global entry_soluong
    global label_tongtien
    global bang_dattour
    global lbl_tong
    global lbl_doanhthu

    root = ctk.CTkToplevel()

    root.title("Đặt Tour Du Lịch")

    root.geometry("1400x850")

    root.configure(
        fg_color=BG
    )

    # MAIN
    main = ctk.CTkFrame(
        root,
        fg_color=BG
    )

    main.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    # TITLE
    title = ctk.CTkLabel(
        main,
        text="🎫 ĐẶT TOUR DU LỊCH",
        font=(FONT, 28, "bold"),
        text_color=PRIMARY
    )

    title.pack(
        pady=(0, 20)
    )

    # =====================================================
    # STATS
    # =====================================================
    stats = ctk.CTkFrame(
        main,
        fg_color="transparent"
    )

    stats.pack(
        fill="x",
        pady=(0, 20)
    )

    # CARD 1
    card1 = ctk.CTkFrame(
        stats,
        fg_color=CARD,
        height=100
    )

    card1.pack(
        side="left",
        expand=True,
        fill="x",
        padx=5
    )

    lbl_tong = ctk.CTkLabel(
        card1,
        text="0",
        font=(FONT, 28, "bold"),
        text_color=PRIMARY
    )

    lbl_tong.pack(
        pady=10
    )

    ctk.CTkLabel(
        card1,
        text="Tổng Đơn",
        font=(FONT, 12),
        text_color=TEXT_MUTED
    ).pack()

    # CARD 2
    card2 = ctk.CTkFrame(
        stats,
        fg_color=CARD,
        height=100
    )

    card2.pack(
        side="left",
        expand=True,
        fill="x",
        padx=5
    )

    lbl_doanhthu = ctk.CTkLabel(
        card2,
        text="0 ₫",
        font=(FONT, 28, "bold"),
        text_color=PINK
    )

    lbl_doanhthu.pack(
        pady=10
    )

    ctk.CTkLabel(
        card2,
        text="Doanh Thu",
        font=(FONT, 12),
        text_color=TEXT_MUTED
    ).pack()

    # =====================================================
    # FORM
    # =====================================================
    form = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15
    )

    form.pack(
        fill="x",
        pady=(0, 20)
    )

    # KHÁCH HÀNG
    ctk.CTkLabel(
        form,
        text="Khách Hàng",
        font=(FONT, 12, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(20, 5)
    )

    combo_khachhang = ctk.CTkComboBox(
        form,
        values=[],
        height=42
    )

    combo_khachhang.pack(
        fill="x",
        padx=20
    )

    # TOUR
    ctk.CTkLabel(
        form,
        text="Tour",
        font=(FONT, 12, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(15, 5)
    )

    combo_tour = ctk.CTkComboBox(
        form,
        values=[],
        height=42,
        command=tinh_tien
    )

    combo_tour.pack(
        fill="x",
        padx=20
    )

    # SỐ LƯỢNG
    ctk.CTkLabel(
        form,
        text="Số Lượng",
        font=(FONT, 12, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(15, 5)
    )

    entry_soluong = ctk.CTkEntry(
        form,
        height=42
    )

    entry_soluong.pack(
        fill="x",
        padx=20
    )

    entry_soluong.insert(
        0,
        "1"
    )

    entry_soluong.bind(
        "<KeyRelease>",
        tinh_tien
    )

    # TỔNG TIỀN
    label_tongtien = ctk.CTkLabel(
        form,
        text="0 ₫",
        font=(FONT, 32, "bold"),
        text_color=PRIMARY
    )

    label_tongtien.pack(
        pady=20
    )

    # BUTTONS
    btn_frame = ctk.CTkFrame(
        form,
        fg_color="transparent"
    )

    btn_frame.pack(
        pady=(0, 20)
    )

    tao_button(
        btn_frame,
        "🧮 Tính Tiền",
        ACCENT,
        PRIMARY_DK,
        tinh_tien
    ).pack(
        side="left",
        padx=5
    )

    tao_button(
        btn_frame,
        "✓ Đặt Tour",
        SUCCESS,
        SUCCESS_DK,
        dat_tour
    ).pack(
        side="left",
        padx=5
    )

    tao_button(
        btn_frame,
        "⟳ Làm Mới",
        WARNING,
        WARNING_DK,
        lam_moi_form
    ).pack(
        side="left",
        padx=5
    )

    # =====================================================
    # TABLE
    # =====================================================
    table_frame = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=15
    )

    table_frame.pack(
        fill="both",
        expand=True
    )

    columns = (
        "Mã Đặt",
        "Mã KH",
        "Mã Tour",
        "Ngày Đặt",
        "Số Lượng",
        "Tổng Tiền"
    )

    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
        "Treeview",
        rowheight=38,
        font=(FONT, 10)
    )

    bang_dattour = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:

        bang_dattour.heading(
            col,
            text=col
        )

        bang_dattour.column(
            col,
            width=180,
            anchor="center"
        )

    bang_dattour.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    # INIT
    load_khachhang()
    load_tour()
    hien_thi_dattour()
    tinh_tien()


# =========================================================
# TEST
# =========================================================
if __name__ == "__main__":

    app = ctk.CTk()

    app.withdraw()

    mo_dattour()

    app.mainloop()