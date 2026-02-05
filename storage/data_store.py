import sqlite3

conn = sqlite3.connect("traffic.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS traffic (
    timestamp TEXT,
    src_ip TEXT,
    protocol TEXT,
    size INTEGER
)
""")
conn.commit()

def store_packet(timestamp, src_ip, protocol, size):
    cursor.execute(
        "INSERT INTO traffic VALUES (?, ?, ?, ?)",
        (timestamp, src_ip, protocol, size)
    )
    conn.commit()
