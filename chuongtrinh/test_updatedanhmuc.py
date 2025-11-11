from common.update_danhmuc import update_danhmuc
while True:
    madm = input("Nhập vào mã danh mục cần cập nhật: ")
    ten_moi = input("Nhập tên danh mục mới: ")
    mota_moi = input("Nhập mô tả mới: ")

    update_danhmuc(madm, ten_moi, mota_moi)

    con = input("TIẾP TỤC (y), THOÁT THÌ NHẤN KÝ TỰ BẤT KỲ: ")
    if con.lower() != "y":
        break
