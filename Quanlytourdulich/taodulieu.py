from database import ket_noi
import random
from datetime import datetime, timedelta


# =========================================
# KẾT NỐI DATABASE
# =========================================
conn = ket_noi()
cursor = conn.cursor()

print("Đang tạo dữ liệu mẫu...")


# =========================================
# XÓA DỮ LIỆU CŨ (OPTIONAL)
# =========================================
try:
    cursor.execute("DELETE FROM dattour")
    cursor.execute("DELETE FROM khachhang")
    cursor.execute("DELETE FROM tours")

    # Reset AUTO_INCREMENT
    cursor.execute("ALTER TABLE dattour AUTO_INCREMENT = 1")
    cursor.execute("ALTER TABLE khachhang AUTO_INCREMENT = 1")
    cursor.execute("ALTER TABLE tours AUTO_INCREMENT = 1")

    conn.commit()

    print("Đã xóa dữ liệu cũ!")
except Exception as e:
    print("Không thể xóa dữ liệu cũ:", e)


# =========================================
# DỮ LIỆU MẪU
# =========================================
dia_diem_list = [
    "Đà Lạt",
    "Phú Quốc",
    "Đà Nẵng",
    "Nha Trang",
    "Sa Pa",
    "Hạ Long",
    "Huế",
    "Cần Thơ",
    "Vũng Tàu",
    "Hà Giang",
    "Quy Nhơn",
    "Mộc Châu"
]

tour_prefix = [
    "Tour Nghỉ Dưỡng",
    "Tour Khám Phá",
    "Tour Biển",
    "Tour Sinh Thái",
    "Tour Gia Đình",
    "Tour Cao Cấp",
    "Tour Trải Nghiệm",
    "Tour Văn Hóa",
    "Tour Ẩm Thực",
    "Tour Check-in"
]

ho_list = [
    "Nguyễn",
    "Trần",
    "Lê",
    "Phạm",
    "Hoàng",
    "Vũ",
    "Phan",
    "Đặng",
    "Bùi",
    "Đỗ"
]

ten_dem = [
    "Văn",
    "Thị",
    "Ngọc",
    "Gia",
    "Minh",
    "Thanh",
    "Quốc",
    "Anh"
]

ten_list = [
    "An",
    "Bình",
    "Huy",
    "Long",
    "Nam",
    "Phương",
    "Mai",
    "Linh",
    "Khánh",
    "Tuấn",
    "Hà",
    "Trang",
    "Vy",
    "Nhung",
    "Khang"
]

dia_chi_list = [
    "Hà Nội",
    "TP Hồ Chí Minh",
    "Đà Nẵng",
    "Huế",
    "Cần Thơ",
    "Hải Phòng",
    "Nha Trang",
    "Đồng Nai",
    "Bình Dương"
]


# =========================================
# TẠO RANDOM DATE
# =========================================
def random_date():
    start_date = datetime(2026, 1, 1)
    end_date = datetime(2026, 12, 31)

    delta = end_date - start_date
    random_days = random.randint(0, delta.days)

    ngay = start_date + timedelta(days=random_days)

    return ngay.strftime("%Y-%m-%d")


# =========================================
# THÊM TOUR
# =========================================
print("Đang thêm TOUR...")

for i in range(100):

    dia_diem = random.choice(dia_diem_list)

    ten_tour = (
        random.choice(tour_prefix)
        + " "
        + dia_diem
        + f" {random.randint(3, 7)}N{random.randint(2, 6)}Đ"
    )

    gia_tour = random.randint(2000000, 20000000)

    ngay_khoi_hanh = random_date()

    so_nguoi = random.randint(10, 60)

    hinh_anh = f"tour_{i+1}.jpg"

    cursor.execute(
        """
        INSERT INTO tours
        (
            ten_tour,
            dia_diem,
            gia_tour,
            ngay_khoi_hanh,
            so_nguoi,
            hinh_anh
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (
            ten_tour,
            dia_diem,
            gia_tour,
            ngay_khoi_hanh,
            so_nguoi,
            hinh_anh
        )
    )

conn.commit()

print("✔ Đã thêm 100 TOUR")


# =========================================
# THÊM KHÁCH HÀNG
# =========================================
print("Đang thêm KHÁCH HÀNG...")

for i in range(100):

    ho_ten = (
        random.choice(ho_list)
        + " "
        + random.choice(ten_dem)
        + " "
        + random.choice(ten_list)
    )

    so_dien_thoai = (
        "0"
        + str(random.randint(300000000, 999999999))
    )

    email = f"khach{i+1}@gmail.com"

    dia_chi = random.choice(dia_chi_list)

    cursor.execute(
        """
        INSERT INTO khachhang
        (
            ho_ten,
            so_dien_thoai,
            email,
            dia_chi
        )
        VALUES (%s, %s, %s, %s)
        """,
        (
            ho_ten,
            so_dien_thoai,
            email,
            dia_chi
        )
    )

conn.commit()

print("✔ Đã thêm 100 KHÁCH HÀNG")


# =========================================
# LẤY DANH SÁCH ID TOUR
# =========================================
cursor.execute("SELECT id, gia_tour FROM tours")
tour_data = cursor.fetchall()

# tour_data = [(id, gia), ...]

# =========================================
# THÊM ĐẶT TOUR
# =========================================
print("Đang thêm ĐẶT TOUR...")

for i in range(150):

    ma_kh = random.randint(1, 100)

    tour = random.choice(tour_data)

    ma_tour = tour[0]
    gia_tour = float(tour[1])

    ngay_dat = random_date()

    so_luong = random.randint(1, 5)

    tong_tien = gia_tour * so_luong

    cursor.execute(
        """
        INSERT INTO dattour
        (
            ma_kh,
            ma_tour,
            ngay_dat,
            so_luong,
            tong_tien
        )
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            ma_kh,
            ma_tour,
            ngay_dat,
            so_luong,
            tong_tien
        )
    )

conn.commit()

print("✔ Đã thêm 150 ĐẶT TOUR")


# =========================================
# ĐÓNG KẾT NỐI
# =========================================
conn.close()

print("\n====================================")
print("THÊM DỮ LIỆU MẪU THÀNH CÔNG!")
print("====================================")
print("Tours      : 100")
print("Khách hàng : 100")
print("Đặt tour   : 150")
print("====================================")