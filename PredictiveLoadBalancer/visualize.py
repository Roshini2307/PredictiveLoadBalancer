import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("metrics.db")
df = pd.read_sql_query("SELECT * FROM system_metrics", conn)

df['cpu'].plot(title="CPU Usage Over Time")
plt.xlabel("Records")
plt.ylabel("CPU %")
plt.show()