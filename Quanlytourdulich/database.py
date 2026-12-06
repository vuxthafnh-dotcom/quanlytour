import pymysql

# =========================
# KẾT NỐI DATABASE
# =========================

def ket_noi():

    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="quanlytourdulich",
        charset="utf8mb4"
    )

# =========================
# TẠO CÁC BẢNG
# =========================

def tao_bang():

    conn = ket_noi()

    cursor = conn.cursor()

    # =====================
    # BẢNG TÀI KHOẢN
    # =====================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS taikhoan (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50),
        password VARCHAR(50),
        role VARCHAR(50)
    )
    """)

    # =====================
    # BẢNG TOUR
    # =====================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tours (
        ma_tour INT AUTO_INCREMENT PRIMARY KEY,
        ten_tour VARCHAR(100),
        dia_diem VARCHAR(100),
        gia_tour DOUBLE,
        ngay_khoi_hanh VARCHAR(50),
        so_nguoi INT
    )
    """)

    # =====================
    # BẢNG KHÁCH HÀNG
    # =====================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS khachhang (
        ma_kh INT AUTO_INCREMENT PRIMARY KEY,
        ho_ten VARCHAR(100),
        so_dien_thoai VARCHAR(20),
        email VARCHAR(100),
        dia_chi VARCHAR(200)
    )
    """)

    # =====================
    # BẢNG ĐẶT TOUR
    # =====================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dattour (
        ma_dat INT AUTO_INCREMENT PRIMARY KEY,
        ma_kh INT,
        ma_tour INT,
        ngay_dat VARCHAR(50),
        so_luong INT,
        tong_tien DOUBLE
    )
    """)

    # =====================
    # THÊM TÀI KHOẢN ADMIN
    # =====================

    cursor.execute("""
    SELECT * FROM taikhoan
    WHERE username='admin'
    """)

    check = cursor.fetchone()

    if not check:

        cursor.execute("""
        INSERT INTO taikhoan
        (username,password,role)

        VALUES
        ('admin','123456','Admin')
        """)

    conn.commit()

    conn.close()