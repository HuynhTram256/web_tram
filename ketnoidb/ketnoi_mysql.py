import pymysql

def connect_mysql():
    try:
        connection = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="qlthuocankhang"
        )
        print("✅ Kết nối MySQL (PyMySQL) thành công!")
        return connection
    except Exception as e:
        print(f"❌ Lỗi kết nối MySQL: {e}")
        return None

if __name__ == "__main__":
    conn = connect_mysql()
    if conn:
        conn.close()
