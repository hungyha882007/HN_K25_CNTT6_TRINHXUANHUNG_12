orders = []
# HÀM TÍNH PHÍ SHIP VÀ PHÂN LOẠI

def tinh_phi_ship(khoang_cach):
    if khoang_cach < 5:
        return 15000, "Nội thành"
    elif khoang_cach < 15:
        return 25000, "Nội vùng"
    elif khoang_cach < 50:
        return 40000, "Đường dài"
    else:
        return 80000, "Hỏa tốc liên tỉnh"

# HIỂN THỊ DANH SÁCH
def hien_thi_danh_sach(ds):
    if len(ds) == 0:
        print("\nDanh sách đơn hàng đang trống!")
        return
    print("-"*100)
    print("\n{:<5}| {:<20}| {:<15}| {:<12}| {:<15}| {:<15}| {:<20}".format(
        "MÃ OD",
        "NGƯỜI NHẬN",
        "TIỀN HÀNG",
        "KHOẢNG CÁCH",
        "PHÍ SHIP",
        "TỔNG COD",
        "TUYẾN"
    ))
    print("-"*100)

    for od in ds:
        print("{:<5}| {:<20}| {:<15}| {:<12}| {:<15}| {:<15}| {:<20}".format(
            od["ma"],
            od["ten"],
            od["tien_hang"],
            od["khoang_cach"],
            od["phi_ship"],
            od["tong_cod"],
            od["tuyen"]
        ))
        print("-"*100)

# THÊM ĐƠN HÀNG
def them_don_hang():
    ma = input("Nhập mã đơn hàng: ").strip()

    if ma == "":
        print("Mã đơn hàng không được rỗng!")
        return

    for od in orders:
        if od["ma"].lower() == ma.lower():
            print("Mã đơn hàng đã tồn tại!")
            return

    ten = input("Nhập tên người nhận: ").strip()

    if ten == "":
        print("Tên người nhận không được rỗng!")
        return

    try:
        tien_hang = float(input("Nhập tiền hàng: "))
        khoang_cach = float(input("Nhập khoảng cách giao hàng (km): "))

        if tien_hang < 0:
            print("Tiền hàng phải >= 0")
            return

        if khoang_cach <= 0:
            print("Khoảng cách phải > 0")
            return

    except:
        print("Dữ liệu nhập không hợp lệ!")
        return

    phi_ship, tuyen = tinh_phi_ship(khoang_cach)

    tong_cod = tien_hang + phi_ship

    order = {
        "ma": ma,
        "ten": ten,
        "tien_hang": tien_hang,
        "khoang_cach": khoang_cach,
        "phi_ship": phi_ship,
        "tong_cod": tong_cod,
        "tuyen": tuyen
    }

    orders.append(order)

    print("Thêm đơn hàng thành công!")


# CẬP NHẬT ĐƠN HÀNG
def cap_nhat_don_hang():
    ma = input("Nhập mã đơn hàng cần cập nhật: ")

    for od in orders:
        if od["ma"].lower() == ma.lower():

            ten = input("Nhập tên mới: ").strip()

            if ten == "":
                print("Tên không được rỗng!")
                return

            try:
                tien_hang = float(input("Nhập tiền hàng mới: "))
                khoang_cach = float(input("Nhập khoảng cách mới: "))

                if tien_hang < 0:
                    print("Tiền hàng phải >= 0")
                    return

                if khoang_cach <= 0:
                    print("Khoảng cách phải > 0")
                    return

            except:
                print("Dữ liệu không hợp lệ!")
                return

            phi_ship, tuyen = tinh_phi_ship(khoang_cach)

            od["ten"] = ten
            od["tien_hang"] = tien_hang
            od["khoang_cach"] = khoang_cach
            od["phi_ship"] = phi_ship
            od["tong_cod"] = tien_hang + phi_ship
            od["tuyen"] = tuyen

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy mã đơn hàng!")

# XÓA ĐƠN HÀNG

def xoa_don_hang():
    ma = input("Nhập mã đơn hàng cần xóa: ")

    for od in orders:
        if od["ma"].lower() == ma.lower():
            xac_nhan = input("Bạn có chắc muốn xóa? (Y/N): ")

            if xac_nhan.lower() == "y":
                orders.remove(od)
                print("Đã xóa đơn hàng!")
            else:
                print("Đã hủy thao tác!")

            return

    print("Không tìm thấy đơn hàng!")


# THỐNG KÊ TUYẾN
def thong_ke():
    noi_thanh = 0
    noi_vung = 0
    duong_dai = 0
    hoa_toc = 0

    for od in orders:
        if od["tuyen"] == "Nội thành":
            noi_thanh += 1

        elif od["tuyen"] == "Nội vùng":
            noi_vung += 1

        elif od["tuyen"] == "Đường dài":
            duong_dai += 1

        else:
            hoa_toc += 1

    print("\n===== THỐNG KÊ =====")
    print("Nội thành:", noi_thanh)
    print("Nội vùng:", noi_vung)
    print("Đường dài:", duong_dai)
    print("Hỏa tốc liên tỉnh:", hoa_toc)

# TÌM KIẾM
def tim_kiem():
    print("\n1. Tìm theo mã")
    print("2. Tìm theo tên")

    chon = input("Chọn: ")

    if chon == "1":
        ma = input("Nhập mã cần tìm: ")

        ket_qua = []

        for od in orders:
            if od["ma"].lower() == ma.lower():
                ket_qua.append(od)

        hien_thi_danh_sach(ket_qua)

    elif chon == "2":
        ten = input("Nhập tên cần tìm: ").lower()

        ket_qua = []

        for od in orders:
            if ten in od["ten"].lower():
                ket_qua.append(od)

        hien_thi_danh_sach(ket_qua)

    else:
        print("Lựa chọn không hợp lệ!")


# MENU
while True:

    print("\n========== MENU ==========")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng")
    print("3. Cập nhật đơn hàng")
    print("4. Xóa đơn hàng")
    print("5. Tìm kiếm đơn hàng")
    print("6. Thống kê tuyến giao")
    print("7. định phí và phân tuyến ")
    print("8. Thoát chương trình")
    print("==========================")

    chon = input("Nhập lựa chọn: ")

    match chon:

        case "1":
            hien_thi_danh_sach(orders)
        case "2":
            them_don_hang()
        case "3":
            cap_nhat_don_hang()
        case "4":
            xoa_don_hang()  
        case "5":
            tim_kiem()     
        case "6":
            thong_ke()      
        case "8":
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ! vui lòng nhập lại ")
