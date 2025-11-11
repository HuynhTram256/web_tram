from ketnoidb.ketnoi_mysql import connect_mysql
from mysql.connector import Error


# Hàm thêm danh mục
def insert_danhmuc(tendm, mota):
    try:
        # Kết nối CSDL
        connection = connect_mysql()
        if connection is None:
            print("❌ Không thể kết nối MySQL.")
            return

        cursor = connection.cursor()
        sql = "INSERT INTO danhmuc (tendm, mota) VALUES (%s, %s)"
        data = (tendm, mota)
        cursor.execute(sql, data)
        connection.commit()

        print(f"✅ Đã thêm danh mục: {tendm}")

    except Error as e:
        print(f"❌ Lỗi khi thêm danh mục: {e}")

    finally:
        if 'connection' in locals():
            try:
                if connection.is_connected():
                    cursor.close()
                    connection.close()
            except:
                # nếu phiên bản connector không có hàm is_connected()
                connection.close()




