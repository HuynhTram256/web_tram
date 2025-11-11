from ketnoidb.ketnoi_mysql import connect_mysql
from pymysql import Error

def delete_danhmuc(madm):
    """
    Hàm xóa danh mục theo mã danh mục (madm)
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

        # Câu truy vấn xóa
        sql = "DELETE FROM danhmuc WHERE madm = %s"
        cursor.execute(sql, (madm,))
        connection.commit()

        # Kiểm tra kết quả
        if cursor.rowcount > 0:
            print(f"✅ Đã xóa danh mục có mã: {madm}")
        else:
            print(f"⚠️ Không tìm thấy danh mục có mã: {madm}")

    except Error as e:
        print(f"❌ Lỗi khi xóa danh mục: {e}")

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
