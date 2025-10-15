import psycopg2
from datetime import datetime

# 🔹 الاتصال بقاعدة البيانات
def get_connection():
    return psycopg2.connect(
        dbname="attendance_db",
        user="postgres",          # ← عدل لليوزر بتاعك
        password="basuoiny 0122",  # ← عدل للباسورد بتاعك
        host="localhost",
        port="5432"
    )

# 🔹 إنشاء جدول الحضور
def create_table():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id SERIAL PRIMARY KEY,
            student_id INT,
            name VARCHAR(100) NOT NULL,
            date DATE NOT NULL,
            time TIME DEFAULT CURRENT_TIME,
            UNIQUE (student_id, date)  -- يمنع تسجيل الطالب أكتر من مرة في نفس اليوم
        )
    """)
    connection.commit()
    cursor.close()
    connection.close()
    #print("✅ Table 'attendance' ready.")


# 🔹 تسجيل الحضور
def mark_attendance(name):
    connection = get_connection()
    cursor = connection.cursor()
    today = datetime.now().date()

    try:
        # هل الطالب ليه student_id بالفعل؟
        cursor.execute("SELECT student_id FROM attendance WHERE name=%s LIMIT 1", (name,))
        record = cursor.fetchone()

        if not record:
            # الطالب أول مرة → نديه student_id جديد
            cursor.execute("SELECT COALESCE(MAX(student_id), 0) + 1 FROM attendance")
            new_id = cursor.fetchone()[0]

            cursor.execute(
                "INSERT INTO attendance (student_id, name, date) VALUES (%s, %s, %s)",
                (new_id, name, today)
            )
            connection.commit()
            print(f"🆕 {name} دخل أول مرة واتسجل في {today}")

        else:
            student_id = record[0]
            try:
                cursor.execute(
                    "INSERT INTO attendance (student_id, name, date) VALUES (%s, %s, %s)",
                    (student_id, name, today)
                )
                connection.commit()
                #print(f"🟢 {name} اتسجل حضوره في {today}")
            except psycopg2.errors.UniqueViolation:
                connection.rollback()
                #print(f"⚠️ {name} مسجل بالفعل النهارده.")

    except Exception as e:
        print("[ERROR]", e)
    finally:
        cursor.close()
        connection.close()


# 🔹 عرض الحضور
def show_attendance():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT student_id, name, date, time
        FROM attendance
        ORDER BY date DESC, time DESC
    """)
    rows = cursor.fetchall()

    print("\n📋 Attendance Records:")
    for row in rows:
        print(f"🆔 {row[0]} | 👤 {row[1]} | 📅 {row[2]} | 🕒 {row[3]}")

    cursor.close()
    connection.close()


