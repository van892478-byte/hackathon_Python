suppliers = []


def tinh_ty_le_loi(loi, tong):
    return (loi / tong) * 100


def xep_hang(ty_le):
    if ty_le < 1:
        return "Xuất sắc"
    elif ty_le < 5:
        return "Đạt chuẩn"
    elif ty_le < 10:
        return "Cảnh báo"
    else:
        return "Rủi ro"


def hien_thi_ds():
    if len(suppliers) == 0:
        print("Danh sách nhà cung cấp rỗng!")
        return

    for ncc in suppliers:
        print(
            f"{ncc['ma']}"
            f"{ncc['ten']}"
            f"{ncc['mat_hang']}"
            f"{ncc['tong_giao']}"
            f"{ncc['hang_loi']}"
            f"{ncc['ty_le_loi']}"
            f"{ncc['hang']}"
        )


def them_ncc():
    while True:
        ma = input("Nhập mã nhà cung cấp: ").strip()

        if ma == "":
            print("Mã không được rỗng!")
            continue

        trung = False

        for ncc in suppliers:
            if ncc["ma"] == ma:
                trung = True
                break

        if trung:
            print("Mã nhà cung cấp đã tồn tại!")
        else:
            break

    while True:
        ten = input("Nhap tên công ty: ").strip()
        if ten != "":
            break
        print("Tên công ty đã bị rỗng, vui lòng nhập lại!")

    while True:
        mat_hang = input("Nhập mặt hàng chính: ").strip()
        if mat_hang != "":
            break
        print("Mặt hàng không được rỗng!")

    while True:
        try:
            tong_giao = int(input("Nhập tổng số lượng hàng đã giao: "))

            if tong_giao > 0:
                break

            print("Số lượng hàng giao phải > 0!")

        except ValueError:
            print("Vui lòng nhập số nguyên!")

    while True:
        try:
            hang_loi = int(input("Nhập số lượng hàng lỗi: "))

            if 0 <= hang_loi <= tong_giao:
                break

            print("Hàng lỗi phải >= 0 và <= tổng hàng đã giao!")

        except ValueError:
            print("Nhập số nguyên!")

    ty_le_loi = tinh_ty_le_loi(hang_loi, tong_giao)
    hang = xep_hang(ty_le_loi)

    suppliers.append(
        {
            "ma": ma,
            "ten": ten,
            "mat_hang": mat_hang,
            "tong_giao": tong_giao,
            "hang_loi": hang_loi,
            "ty_le_loi": ty_le_loi,
            "hang": hang,
        }
    )

    print("Thêm nhà cung cấp thành công!")


def cap_nhat():
    if len(suppliers) == 0:
        print("Danh sách rỗng!")
        return

    ma = input("Nhập mã nhà cung cấp cần cập nhật: ").strip()

    for ncc in suppliers:
        if ncc["ma"] == ma:

            while True:
                mat_hang = input("Nhập mặt hàng mới: ").strip()

                if mat_hang != "":
                    break

                print("không được phép rỗng!")

            while True:
                try:
                    tong_giao = int(input("Nhập tổng giao mới: "))

                    if tong_giao > 0:
                        break

                    print("Tổng hàng giao phải > 0!")

                except ValueError:
                    print("Người dùng vui lòng nhập số nguyên!")

            while True:
                try:
                    hang_loi = int(input("Nhập hàng lỗi mới: "))

                    if 0 <= hang_loi <= tong_giao:
                        break

                    print("Số lượng không hợp lệ")

                except ValueError:
                    print("Người dùng vui lòng nhập số nguyên")

            ty_le_loi = tinh_ty_le_loi(hang_loi, tong_giao)
            hang = xep_hang(ty_le_loi)

            ncc["mat_hang"] = mat_hang
            ncc["tong_giao"] = tong_giao
            ncc["hang_loi"] = hang_loi
            ncc["ty_le_loi"] = ty_le_loi
            ncc["hang"] = hang

            print("Câp nhật thành công!")
            return

    print("Không tìm thấy nhà cung cấp!")


def xoa_ncc():
    if len(suppliers) == 0:
        print("Danh sách trống!")
        return

    ma = input("Nhập mã nhà cung cấp cần xóa: ").strip()

    for ncc in suppliers:
        if ncc["ma"] == ma:

            chon = input(
                "Bạn có chắc muốn xóa nhà cung cấp khỏi mục này không? (Y/N): "
            ).upper()

            if chon == "Y":
                suppliers.remove(ncc)
                print("Đã xóa thành công!")
            else:
                print("Đã hủy xóa")

            return

    print("Không tìm thấy nhà cung cấp!")


def tim_kiem():
    if len(suppliers) == 0:
        print("Danh sách trống!")
        return

    print("1. Tim theo mã")
    print("2. Tìm theo tên")

    lua_chon = input("Nhập lựa chọn: ")

    tim_thay = False

    if lua_chon == "1":
        ma = input("Nhập mã nhà cung cấp: ").strip()

        for ncc in suppliers:
            if ncc["ma"] == ma:
                tim_thay = True

                print(
                    f"{ncc['ma']}"
                    f"{ncc['ten']}"
                    f"{ncc['mat_hang']}"
                    f"{ncc['tong_giao']}"
                    f"{ncc['hang_loi']}"
                    f"{ncc['ty_le_loi']}"
                    + f"{ncc['hang']}"
                )

    elif lua_chon == "2":
        ten = input("Nhập tên cần tìm: ").lower()

        for ncc in suppliers:
            if ten in ncc["ten"].lower():
                tim_thay = True

                print(
                    f"{ncc['ma']}"
                    f"{ncc['ten']}"
                    f"{ncc['mat_hang']}"
                    f"{ncc['tong_giao']}"
                    f"{ncc['hang_loi']}"
                    f"{ncc['hang']}"
                )

    if not tim_thay:
        print("Không tìm thấy nhà cung cấp!")


def thong_ke():
    xuat_sac = 0
    dat_chuan = 0
    canh_bao = 0
    rui_ro = 0

    for ncc in suppliers:
        if ncc["hang"] == "Xuất sắc":
            xuat_sac += 1
        elif ncc["hang"] == "Đạt chuẩn":
            dat_chuan += 1
        elif ncc["hang"] == "Cảnh báo":
            canh_bao += 1
        else:
            rui_ro += 1

    print("Xuất sắc:", xuat_sac)
    print("Đạt chuẩn:", dat_chuan)
    print("Cảnh báo:", canh_bao)
    print("Rủi ro:", rui_ro)


while True:
    print("\n===== QUẢN LÝ NHÀ CUNG CẤP =====")
    print("1. Hiển thị danh sách")
    print("2. Thêm nhà cung cấp")
    print("3. Cập nhật dữ liệu kiểm hàng")
    print("4. Xóa nhà cung cấp")
    print("5. Tìm kiếm nhà cung cấp")
    print("6. Thống kê chất lượng nguồn cung")
    print("7. Thoát")

    chon = input("Người dùng nhập lựa chọn: ")

    match chon:
        case "1":
            hien_thi_ds()

        case "2":
            them_ncc()

        case "3":
            cap_nhat()

        case "4":
            xoa_ncc()

        case "5":
            tim_kiem()

        case "6":
            thong_ke()

        case "7":
            print("pai pai!")
            break

        case _:
            print("Vui lòng chọn đúng chức năng!")
