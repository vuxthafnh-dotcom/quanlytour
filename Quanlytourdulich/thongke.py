import os
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import pymysql
import customtkinter as ctk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

from database import ket_noi


# =========================================================
# THEME
# =========================================================
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

BG = "#F1F5F9"
CARD = "#FFFFFF"
SIDEBAR = "#0F2C59"

PRIMARY = "#2563EB"
PRIMARY_DK = "#1D4ED8"
ACCENT = "#3B82F6"
LIGHT_BLUE = "#60A5FA"

SUCCESS = "#059669"
WARNING = "#F59E0B"
DANGER = "#DC2626"
PURPLE = "#7C3AED"
PINK = "#DB2777"
TEAL = "#0D9488"

TEXT = "#0F172A"
TEXT_MUTED = "#64748B"
BORDER = "#E2E8F0"

FONT = "Segoe UI"


# =========================================================
# HELPERS
# =========================================================
def format_tien(v):
    try:
        return f"{int(v):,} ₫".replace(",", ".")
    except:
        return "0 ₫"


# =========================================================
# DATABASE
# =========================================================
def lay_thongke():
    try:
        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM tours")
        tong_tour = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM khachhang")
        tong_kh = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM dattour")
        tong_dat = cursor.fetchone()[0]

        cursor.execute("SELECT IFNULL(SUM(tong_tien),0) FROM dattour")
        doanh_thu = cursor.fetchone()[0]

        conn.close()

        return (
            tong_tour,
            tong_kh,
            tong_dat,
            doanh_thu or 0,
        )

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
        return 0, 0, 0, 0


def lay_top_tour():
    try:
        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                ten_tour,
                COUNT(ma_dat) as luot_dat,
                IFNULL(SUM(tong_tien),0) as doanh_thu
            FROM tours
            LEFT JOIN dattour
                ON id = id
            GROUP BY tours.ten_tour
            ORDER BY doanh_thu DESC
            LIMIT 10
        """)

        data = cursor.fetchall()
        conn.close()

        return data

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
        return []


# =========================================================
# EXPORT EXCEL
# =========================================================
def xuat_excel():
    try:
        os.makedirs("reports", exist_ok=True)

        data = lay_top_tour()

        wb = Workbook()
        ws = wb.active
        ws.title = "ThongKeDoanhThu"

        # Title
        ws.merge_cells("A1:D1")

        title = ws["A1"]
        title.value = "BÁO CÁO THỐNG KÊ DOANH THU TOUR"
        title.font = Font(size=16, bold=True, color="FFFFFF")
        title.fill = PatternFill("solid", fgColor="0F2C59")
        title.alignment = Alignment(horizontal="center")

        # Date
        ws.merge_cells("A2:D2")
        ws["A2"] = f"Ngày xuất: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
        ws["A2"].alignment = Alignment(horizontal="right")

        headers = [
            "STT",
            "Tên Tour",
            "Lượt Đặt",
            "Doanh Thu",
        ]

        ws.append([])
        ws.append(headers)

        thin = Side(style="thin", color="CBD5E1")

        for cell in ws[4]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="2563EB")
            cell.alignment = Alignment(horizontal="center")
            cell.border = Border(
                left=thin,
                right=thin,
                top=thin,
                bottom=thin,
            )

        for idx, row in enumerate(data, start=1):
            ws.append([
                idx,
                row[0],
                row[1],
                int(row[2]),
            ])

        for row in ws.iter_rows(min_row=5):
            for cell in row:
                cell.border = Border(
                    left=thin,
                    right=thin,
                    top=thin,
                    bottom=thin,
                )
                cell.alignment = Alignment(horizontal="center")

        widths = {
            "A": 10,
            "B": 40,
            "C": 20,
            "D": 25,
        }

        for col, width in widths.items():
            ws.column_dimensions[col].width = width

        path = "reports/bao_cao_thong_ke.xlsx"
        wb.save(path)

        messagebox.showinfo(
            "Thành Công",
            f"Đã xuất báo cáo:\n{os.path.abspath(path)}"
        )

    except Exception as e:
        messagebox.showerror("Lỗi", str(e))


# =========================================================
# UI COMPONENTS
# =========================================================
def tao_stat_card(parent, title, value, icon, color):

    card = ctk.CTkFrame(
        parent,
        fg_color=CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER,
        height=120,
    )
    card.pack(side="left", padx=8, fill="x", expand=True)
    card.pack_propagate(False)

    bar = ctk.CTkFrame(
        card,
        fg_color=color,
        width=6,
        corner_radius=0,
    )
    bar.pack(side="left", fill="y")

    content = ctk.CTkFrame(card, fg_color=CARD)
    content.pack(fill="both", expand=True, padx=16, pady=14)

    top = ctk.CTkFrame(content, fg_color=CARD)
    top.pack(fill="x")

    ctk.CTkLabel(
        top,
        text=title,
        font=(FONT, 11, "bold"),
        text_color=TEXT_MUTED,
    ).pack(side="left")

    icon_box = ctk.CTkFrame(
        top,
        fg_color=color,
        width=36,
        height=36,
        corner_radius=20,
    )
    icon_box.pack(side="right")
    icon_box.pack_propagate(False)

    ctk.CTkLabel(
        icon_box,
        text=icon,
        text_color="white",
        font=(FONT, 15, "bold"),
    ).pack(expand=True)

    value_lbl = ctk.CTkLabel(
        content,
        text=value,
        font=(FONT, 24, "bold"),
        text_color=TEXT,
    )
    value_lbl.pack(anchor="w", pady=(10, 0))

    return value_lbl


# =========================================================
# CHARTS
# =========================================================
def ve_bieudo(frame):

    for w in frame.winfo_children():
        w.destroy()

    data = lay_top_tour()[:6]

    ten = [x[0] for x in data]
    doanhthu = [float(x[2]) for x in data]

    fig = Figure(
        figsize=(7, 4),
        dpi=100,
        facecolor=CARD
    )

    ax = fig.add_subplot(111)
    ax.set_facecolor(CARD)

    if not data:
        ax.text(
            0.5,
            0.5,
            "Không có dữ liệu",
            ha="center",
            va="center",
        )
    else:

        colors = [
            PRIMARY,
            ACCENT,
            LIGHT_BLUE,
            PURPLE,
            TEAL,
            PINK,
        ]

        bars = ax.bar(
            ten,
            doanhthu,
            color=colors[:len(ten)],
            width=0.55,
        )

        ax.set_title(
            "Doanh Thu Theo Tour",
            fontsize=14,
            fontweight="bold",
            color=TEXT,
            pad=14,
        )

        ax.tick_params(axis="x", rotation=15)

        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.3,
        )

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        for bar, val in zip(bars, doanhthu):
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height(),
                f"{int(val):,}".replace(",", "."),
                ha="center",
                va="bottom",
                fontsize=8,
            )

    fig.tight_layout()

    canvas = FigureCanvasTkAgg(fig, frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)


# =========================================================
# TABLE
# =========================================================
def load_table():

    for item in tree.get_children():
        tree.delete(item)

    data = lay_top_tour()

    for i, row in enumerate(data, start=1):

        tag = "even" if i % 2 == 0 else "odd"

        tree.insert(
            "",
            "end",
            values=(
                i,
                row[0],
                row[1],
                format_tien(row[2]),
            ),
            tags=(tag,)
        )


# =========================================================
# REFRESH
# =========================================================
def refresh_dashboard():

    tong_tour, tong_kh, tong_dat, doanh_thu = lay_thongke()

    lbl_tour.configure(text=str(tong_tour))
    lbl_kh.configure(text=str(tong_kh))
    lbl_dat.configure(text=str(tong_dat))
    lbl_dt.configure(text=format_tien(doanh_thu))

    load_table()
    ve_bieudo(chart_frame)


# =========================================================
# MAIN UI
# =========================================================
def mo_thongke():

    global tree
    global chart_frame

    global lbl_tour
    global lbl_kh
    global lbl_dat
    global lbl_dt

    root = ctk.CTkToplevel()

    root.title("Thống Kê")
    root.geometry("1500x900")
    root.configure(fg_color=BG)

    # =====================================================
    # HEADER
    # =====================================================
    header = ctk.CTkFrame(
        root,
        fg_color=SIDEBAR,
        height=110,
        corner_radius=0,
    )
    header.pack(fill="x")
    header.pack_propagate(False)

    header_inner = ctk.CTkFrame(
        header,
        fg_color="transparent",
    )
    header_inner.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=20,
    )

    left = ctk.CTkFrame(
        header_inner,
        fg_color="transparent",
    )
    left.pack(side="left")

    ctk.CTkLabel(
        left,
        text="📊  DASHBOARD THỐNG KÊ",
        font=(FONT, 24, "bold"),
        text_color="white",
    ).pack(anchor="w")

    ctk.CTkLabel(
        left,
        text="Theo dõi doanh thu và hiệu suất hệ thống",
        font=(FONT, 11),
        text_color="#CBD5E1",
    ).pack(anchor="w", pady=(4, 0))

    right = ctk.CTkFrame(
        header_inner,
        fg_color="transparent",
    )
    right.pack(side="right")

    ctk.CTkButton(
        right,
        text="⟳  Làm Mới",
        command=refresh_dashboard,
        fg_color=PRIMARY,
        hover_color=PRIMARY_DK,
        width=130,
        height=42,
        font=(FONT, 13, "bold"),
    ).pack(side="left", padx=6)

    ctk.CTkButton(
        right,
        text="⬇ Xuất Excel",
        command=xuat_excel,
        fg_color=SUCCESS,
        hover_color="#047857",
        width=150,
        height=42,
        font=(FONT, 13, "bold"),
    ).pack(side="left", padx=6)

    # =====================================================
    # MAIN
    # =====================================================
    main = ctk.CTkFrame(root, fg_color=BG)
    main.pack(fill="both", expand=True, padx=24, pady=20)

    # =====================================================
    # STATS
    # =====================================================
    tong_tour, tong_kh, tong_dat, doanh_thu = lay_thongke()

    stats = ctk.CTkFrame(main, fg_color=BG)
    stats.pack(fill="x", pady=(0, 18))

    lbl_tour = tao_stat_card(
        stats,
        "TỔNG TOUR",
        str(tong_tour),
        "✈",
        PRIMARY
    )

    lbl_kh = tao_stat_card(
        stats,
        "KHÁCH HÀNG",
        str(tong_kh),
        "👥",
        SUCCESS
    )

    lbl_dat = tao_stat_card(
        stats,
        "ĐẶT TOUR",
        str(tong_dat),
        "🛒",
        WARNING
    )

    lbl_dt = tao_stat_card(
        stats,
        "DOANH THU",
        format_tien(doanh_thu),
        "₫",
        PINK
    )

    # =====================================================
    # CONTENT
    # =====================================================
    content = ctk.CTkFrame(main, fg_color=BG)
    content.pack(fill="both", expand=True)

    content.grid_columnconfigure(0, weight=2)
    content.grid_columnconfigure(1, weight=1)
    content.grid_rowconfigure(0, weight=1)

    # =====================================================
    # CHART
    # =====================================================
    chart_card = ctk.CTkFrame(
        content,
        fg_color=CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER,
    )
    chart_card.grid(
        row=0,
        column=0,
        sticky="nsew",
        padx=(0, 12),
    )

    ctk.CTkLabel(
        chart_card,
        text="◆ Biểu Đồ Doanh Thu",
        font=(FONT, 15, "bold"),
        text_color=PRIMARY,
    ).pack(anchor="w", padx=20, pady=(18, 0))

    chart_frame = ctk.CTkFrame(
        chart_card,
        fg_color=CARD,
    )
    chart_frame.pack(
        fill="both",
        expand=True,
        padx=12,
        pady=12,
    )

    ve_bieudo(chart_frame)

    # =====================================================
    # TABLE CARD
    # =====================================================
    table_card = ctk.CTkFrame(
        content,
        fg_color=CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER,
    )
    table_card.grid(
        row=0,
        column=1,
        sticky="nsew",
    )

    ctk.CTkLabel(
        table_card,
        text="🏆 TOP TOUR DOANH THU",
        font=(FONT, 15, "bold"),
        text_color=PURPLE,
    ).pack(anchor="w", padx=20, pady=(18, 10))

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "TK.Treeview",
        rowheight=40,
        font=(FONT, 10),
        background=CARD,
        fieldbackground=CARD,
        foreground=TEXT,
        borderwidth=0,
    )

    style.configure(
        "TK.Treeview.Heading",
        background=PRIMARY,
        foreground="white",
        font=(FONT, 10, "bold"),
        padding=8,
    )

    table_frame = tk.Frame(
        table_card,
        bg=CARD,
        highlightthickness=0,
    )
    table_frame.pack(
        fill="both",
        expand=True,
        padx=16,
        pady=(0, 16),
    )

    cols = (
        "Top",
        "Tên Tour",
        "Lượt",
        "Doanh Thu",
    )

    tree = ttk.Treeview(
        table_frame,
        columns=cols,
        show="headings",
        style="TK.Treeview",
    )

    widths = [50, 180, 70, 140]

    for col, w in zip(cols, widths):
        tree.heading(col, text=col)
        tree.column(col, width=w, anchor="center")

    tree.tag_configure("odd", background="#F8FAFC")
    tree.tag_configure("even", background="#FFFFFF")

    vsb = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview,
    )

    tree.configure(yscrollcommand=vsb.set)

    vsb.pack(side="right", fill="y")
    tree.pack(side="left", fill="both", expand=True)

    load_table()


# =========================================================
# TEST
# =========================================================
if __name__ == "__main__":

    root_hidden = ctk.CTk()
    root_hidden.withdraw()

    mo_thongke()

    root_hidden.mainloop()