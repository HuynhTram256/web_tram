from common.delete_danhmuc import delete_danhmuc
while True:
    madm = input("Nhập vào mã danh mục cần xóa: ")
    delete_danhmuc(madm)
    con = input("TIẾP TỤC (y), THOÁT THÌ NHẤN KÝ TỰ BẤT KỲ: ")
    if con.lower() != "y":
        break
