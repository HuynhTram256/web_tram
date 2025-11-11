from ketnoidb.ketnoi_mysql import connect_mysql
from pymysql import Error

def get_danhmuc():
    """
    Hàm lấy danh sách tất cả danh mục từ bảng danhmuc
    """
    connection = None
    cursor = None
    try:
        # Kết nối đến MySQL
        connection = connect_mysql()
        if connection is None:
            print("⚠️ Không thể kết nối MySQL!")
            return

        cursor = connection.cursor()

        # Câu truy vấn lấy dữ liệu
        sql = "SELECT madm, tendm, mota FROM danhmuc"
        cursor.execute(sql)
        records = cursor.fetchall()

        if records:
            print("📋 Danh sách danh mục:")
            print("-" * 60)
            for row in records:
                madm, tendm, mota = row
                print(f"Mã: {madm} | Tên: {tendm} | Mô tả: {mota}")
            print("-" * 60)
        else:
            print("⚠️ Không có danh mục nào trong cơ sở dữ liệu!")

        return records  # có thể trả về danh sách nếu cần xử lý thêm

    except Error as e:
        print(f"❌ Lỗi khi lấy danh sách danh mục: {e}")

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
