import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from PIL import Image, ImageTk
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

BADGE_BLUE  = "#DBEAFE"
BADGE_TEXT  = "#1E40AF"

SUCCESS     = "#059669"
SUCCESS_DK  = "#047857"

WARNING     = "#F59E0B"
WARNING_DK  = "#D97706"

PRICE       = "#DC2626"

TEXT        = "#0F172A"
TEXT_MUTED  = "#64748B"
BORDER      = "#E2E8F0"

FONT_FAMILY = "Segoe UI"


# =========================================
# MỞ GIAO DIỆN TOUR DU LỊCH
# =========================================

def mo_tour_du_lich():

    root = ctk.CTkToplevel()
    root.title("Tour Du Lịch")
    root.geometry("1500x850")
    root.configure(fg_color=BG)
    root.minsize(1200, 750)

    # =====================================
    # STATE
    # =====================================

    state = {
        "tours": [],
        "keyword": "",
        "image_refs": []
    }

    # =====================================
    # HEADER
    # =====================================

    header = ctk.CTkFrame(
        root,
        height=160,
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

    # LEFT BOX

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
        text="✈ KHÁM PHÁ TOUR DU LỊCH",
        font=(FONT_FAMILY, 26, "bold"),
        text_color="white"
    ).pack(anchor="w", pady=(8, 4))

    ctk.CTkLabel(
        left_box,
        text="Hành trình mơ ước - Trải nghiệm trọn vẹn cùng những điểm đến hấp dẫn",
        font=(FONT_FAMILY, 12),
        text_color="#CBD5E1"
    ).pack(anchor="w")

    # BADGE COUNT

    badge_box = ctk.CTkFrame(
        left_box,
        fg_color=PRIMARY,
        corner_radius=20,
        height=32
    )

    badge_box.pack(anchor="w", pady=(14, 0))

    lbl_count = ctk.CTkLabel(
        badge_box,
        text="0 tour có sẵn",
        font=(FONT_FAMILY, 11, "bold"),
        text_color="white"
    )

    lbl_count.pack(padx=14, pady=4)

    # RIGHT BOX

    right_box = ctk.CTkFrame(
        header_inner,
        fg_color="transparent"
    )

    right_box.pack(
        side="right",
        fill="y"
    )

    search_card = ctk.CTkFrame(
        right_box,
        fg_color=CARD,
        corner_radius=14,
        height=56
    )

    search_card.pack(
        side="right",
        pady=20
    )

    entry_search = ctk.CTkEntry(
        search_card,
        placeholder_text="🔍 Tìm tour theo tên hoặc địa điểm...",
        width=340,
        height=42,
        corner_radius=10,
        border_width=0,
        fg_color=CARD,
        text_color=TEXT,
        font=(FONT_FAMILY, 12)
    )

    entry_search.pack(
        side="left",
        padx=(14, 6),
        pady=7
    )

    # =====================================
    # TOOLBAR
    # =====================================

    toolbar = ctk.CTkFrame(
        root,
        fg_color=BG,
        height=56
    )

    toolbar.pack(
        fill="x",
        padx=30,
        pady=(16, 0)
    )

    ctk.CTkLabel(
        toolbar,
        text="◆ Tour nổi bật",
        font=(FONT_FAMILY, 16, "bold"),
        text_color=TEXT
    ).pack(side="left", padx=4)

    ctk.CTkLabel(
        toolbar,
        text="Sắp xếp theo:",
        font=(FONT_FAMILY, 11),
        text_color=TEXT_MUTED
    ).pack(side="right", padx=(0, 8))

    sort_menu = ctk.CTkOptionMenu(
        toolbar,
        values=[
            "Mặc định",
            "Giá: Thấp → Cao",
            "Giá: Cao → Thấp",
            "Tên A-Z"
        ],
        fg_color=CARD,
        button_color=PRIMARY,
        button_hover_color=PRIMARY_DK,
        text_color=TEXT,
        font=(FONT_FAMILY, 11),
        corner_radius=10,
        width=170,
        height=34
    )

    sort_menu.pack(side="right")

    # =====================================
    # MAIN SCROLL AREA
    # =====================================

    main_frame = ctk.CTkFrame(
        root,
        fg_color=BG
    )

    main_frame.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=(12, 20)
    )

    canvas = tk.Canvas(
        main_frame,
        bg=BG,
        highlightthickness=0,
        bd=0
    )

    scrollbar = ctk.CTkScrollbar(
        main_frame,
        orientation="vertical",
        command=canvas.yview
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    canvas.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    scroll_frame = ctk.CTkFrame(
        canvas,
        fg_color=BG
    )

    scroll_window = canvas.create_window(
        (0, 0),
        window=scroll_frame,
        anchor="nw"
    )

    def on_scroll_config(event):
        canvas.configure(
            scrollregion=canvas.bbox("all")
        )

    def on_canvas_config(event):
        canvas.itemconfig(
            scroll_window,
            width=event.width
        )

    scroll_frame.bind(
        "<Configure>",
        on_scroll_config
    )

    canvas.bind(
        "<Configure>",
        on_canvas_config
    )

    def on_mousewheel(event):
        canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    canvas.bind_all(
        "<MouseWheel>",
        on_mousewheel
    )

    # =====================================
    # LOAD DATA
    # =====================================

    try:

        conn = ket_noi()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT ten_tour,
                   dia_diem,
                   gia_tour,
                   hinh_anh
            FROM tours
        """)

        state["tours"] = cursor.fetchall()

        conn.close()

    except Exception as e:

        messagebox.showerror(
            "Lỗi",
            str(e)
        )

        return

    # =====================================
    # SEARCH
    # =====================================

    def on_search(event=None):

        state["keyword"] = entry_search.get().strip().lower()

        render_tours()

    entry_search.bind(
        "<KeyRelease>",
        on_search
    )

    # =====================================
    # CARD TOUR
    # =====================================

    def tao_card(parent, tour, index):

        card = ctk.CTkFrame(
            parent,
            fg_color=CARD,
            corner_radius=16,
            border_width=1,
            border_color=BORDER
        )

        card.pack(
            fill="x",
            pady=10,
            padx=4
        )

        # =================================
        # IMAGE
        # =================================

        image_holder = ctk.CTkFrame(
            card,
            fg_color=SOFT_BLUE,
            corner_radius=12,
            width=270,
            height=190
        )

        image_holder.pack(
            side="left",
            padx=18,
            pady=18
        )

        image_holder.pack_propagate(False)

        try:

            img = Image.open(tour[3])

            img = img.resize((250, 170))

            photo = ImageTk.PhotoImage(img)

            state["image_refs"].append(photo)

            lbl_img = tk.Label(
                image_holder,
                image=photo,
                bg=SOFT_BLUE,
                bd=0
            )

            lbl_img.pack(
                fill="both",
                expand=True,
                padx=10,
                pady=10
            )

        except Exception:

            ctk.CTkLabel(
                image_holder,
                text="🏞\nKhông có hình ảnh",
                font=(FONT_FAMILY, 13),
                text_color=TEXT_MUTED
            ).pack(fill="both", expand=True)

        # =================================
        # INFO
        # =================================

        info = ctk.CTkFrame(
            card,
            fg_color=CARD
        )

        info.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(4, 20),
            pady=20
        )

        # BADGE

        if index % 3 == 0:
            badge_text = "🔥 HOT"
            badge_color = PRICE

        elif index % 3 == 1:
            badge_text = "✨ MỚI"
            badge_color = SUCCESS

        else:
            badge_text = "⭐ NỔI BẬT"
            badge_color = PRIMARY

        badge = ctk.CTkFrame(
            info,
            fg_color=badge_color,
            corner_radius=12,
            height=24
        )

        badge.pack(anchor="w")

        ctk.CTkLabel(
            badge,
            text=badge_text,
            font=(FONT_FAMILY, 10, "bold"),
            text_color="white"
        ).pack(padx=10, pady=2)

        # TOUR NAME

        ctk.CTkLabel(
            info,
            text=str(tour[0]),
            font=(FONT_FAMILY, 20, "bold"),
            text_color=TEXT,
            anchor="w",
            justify="left",
            wraplength=800
        ).pack(anchor="w", pady=(10, 6))

        # META

        meta_row = ctk.CTkFrame(
            info,
            fg_color=CARD
        )

        meta_row.pack(anchor="w", pady=(0, 8))

        ctk.CTkLabel(
            meta_row,
            text="📍 " + str(tour[1]),
            font=(FONT_FAMILY, 12),
            text_color=TEXT_MUTED
        ).pack(side="left", padx=(0, 18))

        ctk.CTkLabel(
            meta_row,
            text="🕒 3N2Đ",
            font=(FONT_FAMILY, 12),
            text_color=TEXT_MUTED
        ).pack(side="left", padx=(0, 18))

        ctk.CTkLabel(
            meta_row,
            text="⭐ 4.8/5",
            font=(FONT_FAMILY, 12),
            text_color=WARNING_DK
        ).pack(side="left")

        # DESCRIPTION

        ctk.CTkLabel(
            info,
            text="Khám phá những điểm đến tuyệt vời với dịch vụ chuyên nghiệp, lịch trình hấp dẫn.",
            font=(FONT_FAMILY, 11),
            text_color=TEXT_MUTED,
            anchor="w",
            justify="left",
            wraplength=820
        ).pack(anchor="w", pady=(0, 12))

        # BOTTOM ROW

        bottom_row = ctk.CTkFrame(
            info,
            fg_color=CARD
        )

        bottom_row.pack(
            fill="x",
            anchor="w"
        )

        # PRICE

        price_box = ctk.CTkFrame(
            bottom_row,
            fg_color=CARD
        )

        price_box.pack(side="left")

        ctk.CTkLabel(
            price_box,
            text="Giá chỉ từ",
            font=(FONT_FAMILY, 10),
            text_color=TEXT_MUTED
        ).pack(anchor="w")

        try:

            gia_text = f"{int(tour[2]):,} VNĐ".replace(",", ".")

        except Exception:

            gia_text = f"{tour[2]} VNĐ"

        ctk.CTkLabel(
            price_box,
            text=gia_text,
            font=(FONT_FAMILY, 22, "bold"),
            text_color=PRICE
        ).pack(anchor="w")

        # BUTTONS

        btn_box = ctk.CTkFrame(
            bottom_row,
            fg_color=CARD
        )

        btn_box.pack(side="right")

        ctk.CTkButton(
            btn_box,
            text="Xem Chi Tiết",
            fg_color=CARD,
            hover_color=SOFT_BLUE,
            text_color=PRIMARY,
            border_width=2,
            border_color=PRIMARY,
            font=(FONT_FAMILY, 12, "bold"),
            corner_radius=10,
            height=42,
            width=140,
            cursor="hand2",
            command=lambda t=tour: messagebox.showinfo(
                "Chi Tiết Tour",
                f"Tour: {t[0]}\nĐịa điểm: {t[1]}"
            )
        ).pack(side="left", padx=6)

        ctk.CTkButton(
            btn_box,
            text="Đặt Tour Ngay →",
            fg_color=PRIMARY,
            hover_color=PRIMARY_DK,
            text_color="white",
            font=(FONT_FAMILY, 12, "bold"),
            corner_radius=10,
            height=42,
            width=160,
            cursor="hand2",
            command=lambda t=tour: messagebox.showinfo(
                "Đặt Tour",
                f"Đã chọn tour: {t[0]}"
            )
        ).pack(side="left", padx=6)

    # =====================================
    # RENDER TOURS
    # =====================================

    def render_tours():

        # XÓA CARD CŨ

        for widget in scroll_frame.winfo_children():
            widget.destroy()

        state["image_refs"].clear()

        data = list(state["tours"])

        keyword = state["keyword"]

        # FILTER

        if keyword:

            data = [
                t for t in data
                if keyword in str(t[0]).lower()
                or keyword in str(t[1]).lower()
            ]

        # SORT

        sort_value = sort_menu.get()

        if sort_value == "Giá: Thấp → Cao":

            data.sort(
                key=lambda t: float(t[2]) if t[2] else 0
            )

        elif sort_value == "Giá: Cao → Thấp":

            data.sort(
                key=lambda t: float(t[2]) if t[2] else 0,
                reverse=True
            )

        elif sort_value == "Tên A-Z":

            data.sort(
                key=lambda t: str(t[0]).lower()
            )

        # UPDATE COUNT

        lbl_count.configure(
            text=f"{len(data)} tour có sẵn"
        )

        # EMPTY

        if len(data) == 0:

            empty = ctk.CTkFrame(
                scroll_frame,
                fg_color=CARD,
                corner_radius=16,
                border_width=1,
                border_color=BORDER
            )

            empty.pack(
                fill="x",
                pady=40,
                padx=4
            )

            ctk.CTkLabel(
                empty,
                text="🔍\nKhông tìm thấy tour phù hợp",
                font=(FONT_FAMILY, 14, "bold"),
                text_color=TEXT_MUTED
            ).pack(pady=40)

            return

        # RENDER

        for i, tour in enumerate(data):

            tao_card(
                scroll_frame,
                tour,
                i
            )

    # =====================================
    # SORT EVENT
    # =====================================

    sort_menu.configure(
        command=lambda value: render_tours()
    )

    # =====================================
    # FIRST RENDER
    # =====================================

    render_tours()


# =========================================
# TEST
# =========================================

if __name__ == "__main__":

    root_hidden = ctk.CTk()

    root_hidden.withdraw()

    mo_tour_du_lich()

    root_hidden.mainloop()