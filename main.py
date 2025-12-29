import os
import psycopg2

# 從環境變數拿 DATABASE_URL
DATABASE_URL = os.getenv("DATABASE_URL")
conn = psycopg2.connect(DATABASE_URL)
cursor = conn.cursor()

# 建表格 (如果還沒建)
cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
""")
conn.commit()

# 插入資料
cursor.execute(
    "INSERT INTO messages (name, role, message) VALUES (%s, %s, %s)",
    ("Alice", "user", "Hello World")
)
conn.commit()

# 查詢資料
cursor.execute("SELECT * FROM messages")
rows = cursor.fetchall()
for row in rows:
    print(row)

# 刪除資料
# cursor.execute("DELETE FROM messages WHERE name=%s", ("Alice",))
# conn.commit()

cursor.close()
conn.close()