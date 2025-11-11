from ketnoidb.ketnoi_mysql import connect_mysql
from pymysql import Error

def update_danhmuc(madm, ten_moi, mota_moi):
    """
    Hàm cập nhật tên và mô tả của danh mục dựa theo mã danh mục (madm)
    """
    connection = None
    cursor = None
    try:
        # Kết nối MySQL
        connection = connect_mysql()
        if connection is None:
            print("⚠️ Không thể kết nối MySQL!")
            return

        cursor = connection.cursor()

        # Câu truy vấn cập nhật
        sql = "UPDATE danhmuc SET tendm = %s, mota = %s WHERE madm = %s"
        data = (ten_moi, mota_moi, madm)

        cursor.execute(sql, data)
        connection.commit()

        # Kiểm tra kết quả
        if cursor.rowcount > 0:
            print(f"✅ Đã cập nhật danh mục có mã {madm} thành công!")
        else:
            print(f"⚠️ Không tìm thấy danh mục có mã {madm} để cập nhật.")

    except Error as e:
        print(f"❌ Lỗi khi cập nhật danh mục: {e}")

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
