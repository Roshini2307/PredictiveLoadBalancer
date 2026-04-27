import psutil
import sqlite3
import time

conn = sqlite3.connect("metrics.db")
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS system_metrics (
    cpu REAL,
    memory REAL,
    processes INTEGER,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

print("Collecting system metrics... Press Ctrl+C to stop")

while True:
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent
    processes = len(psutil.pids())

    cursor.execute(
        "INSERT INTO system_metrics (cpu, memory, processes) VALUES (?, ?, ?)",
        (cpu, memory, processes)
    )
    conn.commit()

    print(f"CPU: {cpu}%, Memory: {memory}%, Processes: {processes}")

    time.sleep(5)