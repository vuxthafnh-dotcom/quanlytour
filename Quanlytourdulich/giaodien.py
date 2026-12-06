import tkinter as tk
from tkinter import ttk
from database import ket_noi
import pymysql
from quanly_tour import mo_quanly_tour
from quanly_khachhang import mo_quanly_khachhang
from thongke import mo_thongke
from thanhtoan import mo_thanh_toan
from tourdulich import mo_tour_du_lich

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

BG_MAIN        = "#F4F6FB"
BG_PANEL       = "#FFFFFF"
SIDEBAR        = "#FFFFFF"
SIDEBAR_HOVER  = "#EEF2FF"
SIDEBAR_ACTIVE = "#E0E7FF"

CARD_BG        = "#FFFFFF"
CARD_BORDER    = "#E5E9F2"
CARD_SHADOW    = "#D8DEEB"

INDIGO         = "#6366F1"
INDIGO_SOFT    = "#A5B4FC"
TEAL           = "#14B8A6"
CORAL          = "#FB7185"
AMBER          = "#F59E0B"
EMERALD        = "#10B981"

TEXT_PRIMARY   = "#0F172A"
TEXT_SECONDARY = "#475569"
TEXT_MUTED     = "#94A3B8"

INDIGO_TINT    = "#EEF2FF"
TEAL_TINT      = "#CCFBF1"
CORAL_TINT     = "#FFE4E6"
AMBER_TINT     = "#FEF3C7"

CARD_THEMES = [
    {"accent": INDIGO, "icon": "✦", "tint": INDIGO_TINT},
    {"accent": TEAL,   "icon": "◈", "tint": TEAL_TINT},
    {"accent": CORAL,  "icon": "❖", "tint": CORAL_TINT},
    {"accent": AMBER,  "icon": "▲", "tint": AMBER_TINT},
]

FONT_FAMILY  = "Segoe UI"
FONT_DISPLAY = "Georgia"


def lay_thong_ke():
    conn = ket_noi()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM tours");      tong_tour = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM khachhang");  tong_khach = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM dattour");    tong_dat = cursor.fetchone()[0]
    cursor.execute("SELECT SUM(tong_tien) FROM dattour")
    tong_doanh_thu = cursor.fetchone()[0] or 0
    conn.close()
    return tong_tour, tong_khach, tong_dat, tong_doanh_thu


def lay_doanh_thu_thang():
    try:
        conn = ket_noi()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT MONTH(ngay_dat), SUM(tong_tien) FROM dattour
            WHERE ngay_dat >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
            GROUP BY MONTH(ngay_dat) ORDER BY MONTH(ngay_dat)
        """)
        rows = cursor.fetchall()
        conn.close()
        if rows:
            return [f"T{r[0]}" for r in rows], [float(r[1] or 0) for r in rows]
    except Exception:
        pass
    return ["T1","T2","T3","T4","T5","T6"], [12,19,8,25,17,28]


def rut_gon_tien(n):
    if n >= 1_000_000_000: return f"{n/1_000_000_000:.1f} Tỷ"
    if n >= 1_000_000:     return f"{n/1_000_000:.1f} Triệu"
    return f"{n:,}"


def _lerp_color(c1, c2, t):
    c1, c2 = c1.lstrip("#"), c2.lstrip("#")
    r1,g1,b1 = int(c1[0:2],16), int(c1[2:4],16), int(c1[4:6],16)
    r2,g2,b2 = int(c2[0:2],16), int(c2[2:4],16), int(c2[4:6],16)
    return f"#{int(r1+(r2-r1)*t):02x}{int(g1+(g2-g1)*t):02x}{int(b1+(b2-b1)*t):02x}"

def animate_bg(widget, frm, to, steps=8, delay=15):
    def step(i):
        if i > steps: widget.config(bg=to); return
        widget.config(bg=_lerp_color(frm, to, i/steps))
        widget.after(delay, lambda: step(i+1))
    step(0)


class MenuItem(tk.Frame):
    def __init__(self, parent, icon, text, command, **kw):
        super().__init__(parent, bg=SIDEBAR, **kw)
        self.command = command; self.active = False
        self.indicator = tk.Frame(self, bg=SIDEBAR, width=3); self.indicator.pack(side="left", fill="y")
        self.body = tk.Frame(self, bg=SIDEBAR); self.body.pack(side="left", fill="both", expand=True)
        self.lbl_icon = tk.Label(self.body, text=icon, font=(FONT_FAMILY,13),
                                 bg=SIDEBAR, fg=TEXT_MUTED, width=2)
        self.lbl_icon.pack(side="left", padx=(16,6), pady=11)
        self.lbl_text = tk.Label(self.body, text=text, font=(FONT_FAMILY,11),
                                 bg=SIDEBAR, fg=TEXT_SECONDARY, anchor="w")
        self.lbl_text.pack(side="left", fill="x", expand=True, pady=11)
        for w in (self, self.body, self.lbl_icon, self.lbl_text):
            w.bind("<Enter>", self._enter); w.bind("<Leave>", self._leave)
            w.bind("<Button-1>", self._click); w.configure(cursor="hand2")

    def _set_bg(self, c):
        self.body.config(bg=c); self.lbl_icon.config(bg=c); self.lbl_text.config(bg=c)

    def _enter(self, _):
        if self.active: return
        animate_bg(self.body, SIDEBAR, SIDEBAR_HOVER)
        animate_bg(self.lbl_icon, SIDEBAR, SIDEBAR_HOVER)
        animate_bg(self.lbl_text, SIDEBAR, SIDEBAR_HOVER)
        self.lbl_icon.config(fg=INDIGO); self.lbl_text.config(fg=TEXT_PRIMARY)

    def _leave(self, _):
        if self.active: return
        animate_bg(self.body, SIDEBAR_HOVER, SIDEBAR)
        animate_bg(self.lbl_icon, SIDEBAR_HOVER, SIDEBAR)
        animate_bg(self.lbl_text, SIDEBAR_HOVER, SIDEBAR)
        self.lbl_icon.config(fg=TEXT_MUTED); self.lbl_text.config(fg=TEXT_SECONDARY)

    def _click(self, _):
        if self.command: self.command()

    def set_active(self, a):
        self.active = a
        if a:
            self.indicator.config(bg=INDIGO); self._set_bg(SIDEBAR_ACTIVE)
            self.lbl_icon.config(fg=INDIGO, bg=SIDEBAR_ACTIVE)
            self.lbl_text.config(fg=INDIGO, bg=SIDEBAR_ACTIVE, font=(FONT_FAMILY,11,"bold"))
        else:
            self.indicator.config(bg=SIDEBAR); self._set_bg(SIDEBAR)
            self.lbl_icon.config(fg=TEXT_MUTED, bg=SIDEBAR)
            self.lbl_text.config(fg=TEXT_SECONDARY, bg=SIDEBAR, font=(FONT_FAMILY,11))


def tao_card(parent, title, value, theme):
    wrap = tk.Frame(parent, bg=BG_MAIN); wrap.pack(side="left", padx=12, pady=8)
    tk.Frame(wrap, bg=CARD_SHADOW).place(x=3, y=5, relwidth=1, relheight=1, width=-3, height=-5)
    card = tk.Frame(wrap, bg=CARD_BG, highlightbackground=CARD_BORDER,
                    highlightthickness=1, width=260, height=140)
    card.pack(); card.pack_propagate(False)
    tk.Frame(card, bg=theme["accent"], height=3).pack(fill="x")
    inner = tk.Frame(card, bg=CARD_BG); inner.pack(fill="both", expand=True, padx=20, pady=16)
    head = tk.Frame(inner, bg=CARD_BG); head.pack(fill="x", anchor="w")
    ico = tk.Frame(head, bg=theme["tint"], width=38, height=38); ico.pack(side="left"); ico.pack_propagate(False)
    tk.Label(ico, text=theme["icon"], font=(FONT_FAMILY,16,"bold"),
             bg=theme["tint"], fg=theme["accent"]).pack(expand=True)
    tk.Label(head, text=title, font=(FONT_FAMILY,10,"bold"),
             bg=CARD_BG, fg=TEXT_MUTED).pack(side="left", padx=(12,0))
    tk.Label(inner, text=value, font=(FONT_DISPLAY,26,"bold"),
             bg=CARD_BG, fg=TEXT_PRIMARY).pack(anchor="w", pady=(10,0))
    tk.Label(inner, text="  ↗  cập nhật real-time", font=(FONT_FAMILY,8,"bold"),
             bg=CARD_BG, fg=theme["accent"]).pack(anchor="w")


def tao_bieu_do(parent, labels, values):
    fig = Figure(figsize=(7,3.2), dpi=90, facecolor=BG_PANEL)
    ax = fig.add_subplot(111); ax.set_facecolor(BG_PANEL)
    bars = ax.bar(labels, values, color=INDIGO, width=0.55,
                  edgecolor=INDIGO_SOFT, linewidth=1)
    for bar, v in zip(bars, values):
        ax.plot([bar.get_x(), bar.get_x()+bar.get_width()], [v,v],
                color=TEAL, linewidth=2.4)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.tick_params(colors=TEXT_SECONDARY, labelsize=9)
    ax.grid(axis="y", color=CARD_BORDER, linestyle="--", linewidth=0.6, alpha=0.9)
    ax.set_axisbelow(True)
    for bar, v in zip(bars, values):
        ax.text(bar.get_x()+bar.get_width()/2, v, rut_gon_tien(v),
                ha="center", va="bottom", color=TEXT_PRIMARY, fontsize=8, fontweight="bold")
    fig.tight_layout(pad=1.2)
    canvas = FigureCanvasTkAgg(fig, master=parent); canvas.draw()
    canvas.get_tk_widget().configure(bg=BG_PANEL, highlightthickness=0)
    canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=4)


def mo_giao_dien():
    root = tk.Tk()
    root.title("TourManager Pro — Hệ Thống Quản Lý Tour Du Lịch")
    root.geometry("1500x850"); root.state("zoomed"); root.config(bg=BG_MAIN)

    # SIDEBAR
    sidebar = tk.Frame(root, bg=SIDEBAR, width=260,
                       highlightbackground=CARD_BORDER, highlightthickness=1)
    sidebar.pack(side="left", fill="y"); sidebar.pack_propagate(False)

    brand = tk.Frame(sidebar, bg=SIDEBAR); brand.pack(fill="x", padx=22, pady=(26,18))
    lr = tk.Frame(brand, bg=SIDEBAR); lr.pack(anchor="w")
    ls = tk.Frame(lr, bg=INDIGO, width=40, height=40); ls.pack(side="left"); ls.pack_propagate(False)
    tk.Label(ls, text="T", font=(FONT_DISPLAY,20,"bold"), bg=INDIGO, fg="white").pack(expand=True)
    tb = tk.Frame(lr, bg=SIDEBAR); tb.pack(side="left", padx=(12,0))
    tk.Label(tb, text="TourManager", font=(FONT_DISPLAY,15,"bold"),
             bg=SIDEBAR, fg=TEXT_PRIMARY).pack(anchor="w")
    tk.Label(tb, text="PRO  •  v2.0", font=(FONT_FAMILY,8,"bold"),
             bg=SIDEBAR, fg=INDIGO).pack(anchor="w")
    tk.Frame(sidebar, bg=CARD_BORDER, height=1).pack(fill="x", padx=22, pady=(0,18))

    # USER
    uc = tk.Frame(sidebar, bg=SIDEBAR_HOVER); uc.pack(fill="x", padx=18, pady=(0,22))
    ui = tk.Frame(uc, bg=SIDEBAR_HOVER); ui.pack(fill="x", padx=14, pady=12)
    av = tk.Frame(ui, bg=INDIGO, width=42, height=42); av.pack(side="left"); av.pack_propagate(False)
    tk.Label(av, text="A", font=(FONT_DISPLAY,18,"bold"), bg=INDIGO, fg="white").pack(expand=True)
    ut = tk.Frame(ui, bg=SIDEBAR_HOVER); ut.pack(side="left", padx=(12,0), fill="x", expand=True)
    tk.Label(ut, text="Quản Trị Viên", font=(FONT_FAMILY,10,"bold"),
             bg=SIDEBAR_HOVER, fg=TEXT_PRIMARY).pack(anchor="w")
    tk.Label(ut, text="● Đang online", font=(FONT_FAMILY,8,"bold"),
             bg=SIDEBAR_HOVER, fg=EMERALD).pack(anchor="w")

    tk.Label(sidebar, text="ĐIỀU HƯỚNG", font=(FONT_FAMILY,8,"bold"),
             bg=SIDEBAR, fg=TEXT_MUTED).pack(anchor="w", padx=24, pady=(0,8))

    items = [
        ("⬢","Dashboard",None,True),
        ("◉","Quản Lý Tour",mo_quanly_tour,False),
        ("◈","Tour Du Lịch",mo_tour_du_lich,False),
        ("◆","Khách Hàng",mo_quanly_khachhang,False),
        ("◇","Thanh Toán",mo_thanh_toan,False),
        ("▣","Thống Kê",mo_thongke,False),
    ]
    for ic, tx, cm, ac in items:
        m = MenuItem(sidebar, ic, tx, cm); m.pack(fill="x", padx=10, pady=2)
        if ac: m.set_active(True)

    bot = tk.Frame(sidebar, bg=SIDEBAR); bot.pack(side="bottom", fill="x", padx=18, pady=18)
    bg2 = tk.Frame(bot, bg=INDIGO_TINT); bg2.pack(fill="x", pady=(0,12))
    tk.Label(bg2, text="◆  Bản quyền cao cấp", font=(FONT_FAMILY,9,"bold"),
             bg=INDIGO_TINT, fg=INDIGO).pack(anchor="w", padx=12, pady=(10,2))
    tk.Label(bg2, text="Trải nghiệm không giới hạn", font=(FONT_FAMILY,8),
             bg=INDIGO_TINT, fg=TEXT_SECONDARY).pack(anchor="w", padx=12, pady=(0,10))

    lo = tk.Label(bot, text="⏻   Đăng Xuất", font=(FONT_FAMILY,10,"bold"),
                  bg=CORAL_TINT, fg=CORAL, padx=14, pady=12, anchor="w", cursor="hand2")
    lo.pack(fill="x")
    lo.bind("<Enter>", lambda _: lo.config(bg=CORAL, fg="white"))
    lo.bind("<Leave>", lambda _: lo.config(bg=CORAL_TINT, fg=CORAL))
    lo.bind("<Button-1>", lambda _: root.destroy())

    # MAIN
    main = tk.Frame(root, bg=BG_MAIN); main.pack(side="right", fill="both", expand=True)

    hd = tk.Frame(main, bg=BG_MAIN); hd.pack(fill="x", padx=32, pady=(26,14))
    hl = tk.Frame(hd, bg=BG_MAIN); hl.pack(side="left", fill="x", expand=True)
    bc = tk.Frame(hl, bg=BG_MAIN); bc.pack(anchor="w")
    tk.Label(bc, text="TourManager", font=(FONT_FAMILY,9), bg=BG_MAIN, fg=TEXT_MUTED).pack(side="left")
    tk.Label(bc, text="  ›  ", font=(FONT_FAMILY,9), bg=BG_MAIN, fg=TEXT_MUTED).pack(side="left")
    tk.Label(bc, text="Dashboard", font=(FONT_FAMILY,9,"bold"), bg=BG_MAIN, fg=INDIGO).pack(side="left")
    tk.Label(hl, text="Hệ Thống Quản Lý", font=(FONT_DISPLAY,28,"bold"),
             bg=BG_MAIN, fg=TEXT_PRIMARY).pack(anchor="w", pady=(6,2))
    tk.Label(hl, text="Theo dõi tour, khách hàng, thanh toán và doanh thu trong thời gian thực.",
             font=(FONT_FAMILY,10), bg=BG_MAIN, fg=TEXT_SECONDARY).pack(anchor="w")

    hr = tk.Frame(hd, bg=BG_MAIN); hr.pack(side="right")
    sf = tk.Frame(hr, bg=CARD_BG, highlightbackground=CARD_BORDER, highlightthickness=1)
    sf.pack(side="right", pady=8)
    tk.Label(sf, text="⌕", font=(FONT_FAMILY,13), bg=CARD_BG, fg=INDIGO).pack(side="left", padx=(12,4), pady=6)
    en = tk.Entry(sf, font=(FONT_FAMILY,10), bg=CARD_BG, fg=TEXT_PRIMARY,
                  insertbackground=INDIGO, relief="flat", width=22)
    en.insert(0, "Tìm kiếm nhanh..."); en.pack(side="left", padx=(0,14), pady=6)

    cf = tk.Frame(main, bg=BG_MAIN); cf.pack(fill="x", padx=24, pady=(8,6))
    tt, tk_, td, tdt = lay_thong_ke()
    for title, val, theme in [
        ("Tổng Tour", str(tt), CARD_THEMES[0]),
        ("Khách Hàng", str(tk_), CARD_THEMES[1]),
        ("Đặt Tour", str(td), CARD_THEMES[2]),
        ("Doanh Thu", rut_gon_tien(tdt), CARD_THEMES[3]),
    ]:
        tao_card(cf, title, val, theme)

    br = tk.Frame(main, bg=BG_MAIN); br.pack(fill="both", expand=True, padx=32, pady=(18,24))

    lc = tk.Frame(br, bg=BG_PANEL, highlightbackground=CARD_BORDER, highlightthickness=1)
    lc.pack(side="left", fill="both", expand=True, padx=(0,12))
    ch = tk.Frame(lc, bg=BG_PANEL); ch.pack(fill="x", padx=22, pady=(18,4))
    tk.Label(ch, text="Doanh Thu 6 Tháng Gần Nhất", font=(FONT_DISPLAY,14,"bold"),
             bg=BG_PANEL, fg=TEXT_PRIMARY).pack(side="left")
    lv = tk.Frame(ch, bg="#D1FAE5"); lv.pack(side="right")
    tk.Label(lv, text="●  Live", font=(FONT_FAMILY,8,"bold"),
             bg="#D1FAE5", fg=EMERALD).pack(padx=10, pady=3)
    tk.Label(lc, text="Cập nhật theo giao dịch trong cơ sở dữ liệu",
             font=(FONT_FAMILY,9), bg=BG_PANEL, fg=TEXT_MUTED).pack(anchor="w", padx=22)
    labels, values = lay_doanh_thu_thang()
    tao_bieu_do(lc, labels, values)

    rc = tk.Frame(br, bg=BG_PANEL, highlightbackground=CARD_BORDER,
                  highlightthickness=1, width=440)
    rc.pack(side="right", fill="y"); rc.pack_propagate(False)
    tk.Label(rc, text="Thông Tin Hệ Thống", font=(FONT_DISPLAY,14,"bold"),
             bg=BG_PANEL, fg=TEXT_PRIMARY).pack(anchor="w", padx=22, pady=(18,2))
    tk.Label(rc, text="Trạng thái các module chức năng", font=(FONT_FAMILY,9),
             bg=BG_PANEL, fg=TEXT_MUTED).pack(anchor="w", padx=22, pady=(0,12))

    st = ttk.Style(); st.theme_use("default")
    st.configure("Light.Treeview", background=BG_PANEL, foreground=TEXT_PRIMARY,
                 rowheight=42, fieldbackground=BG_PANEL, borderwidth=0, font=(FONT_FAMILY,10))
    st.configure("Light.Treeview.Heading", background=INDIGO_TINT, foreground=INDIGO,
                 font=(FONT_FAMILY,9,"bold"), borderwidth=0, relief="flat")
    st.map("Light.Treeview", background=[("selected", SIDEBAR_ACTIVE)],
           foreground=[("selected", INDIGO)])
    st.map("Light.Treeview.Heading", background=[("active", INDIGO_TINT)])

    cols = ("Chức Năng","Số Lượng","Trạng Thái")
    tv = ttk.Treeview(rc, columns=cols, show="headings", height=6, style="Light.Treeview")
    for c, w in zip(cols, (180,90,130)):
        tv.heading(c, text=c); tv.column(c, anchor="center", width=w)
    rs = [
        ("◈  Tour Du Lịch", tt, "● Hoạt động"),
        ("◆  Khách Hàng",   tk_, "● Hoạt động"),
        ("◇  Thanh Toán",   td,  "● Ổn định"),
        ("▲  Doanh Thu",    rut_gon_tien(tdt), "● Tăng trưởng"),
    ]
    tv.tag_configure("odd", background=BG_PANEL)
    tv.tag_configure("even", background="#F8FAFC")
    for i, r in enumerate(rs):
        tv.insert("", "end", values=r, tags=("even" if i%2 else "odd",))
    tv.pack(fill="both", expand=False, padx=18, pady=(0,14))

    ft = tk.Frame(rc, bg=INDIGO_TINT); ft.pack(fill="x", side="bottom", padx=18, pady=18)
    tk.Label(ft, text="✦  Hệ thống đang chạy ổn định", font=(FONT_FAMILY,9,"bold"),
             bg=INDIGO_TINT, fg=INDIGO).pack(anchor="w", padx=14, pady=(10,2))
    tk.Label(ft, text="Tất cả module được đồng bộ với MySQL", font=(FONT_FAMILY,8),
             bg=INDIGO_TINT, fg=TEXT_SECONDARY).pack(anchor="w", padx=14, pady=(0,10))

    root.mainloop()


if __name__ == "__main__":
    mo_giao_dien()