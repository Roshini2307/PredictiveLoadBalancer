import pandas as pd
import sqlite3
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

conn = sqlite3.connect("metrics.db")
df = pd.read_sql_query("SELECT * FROM system_metrics", conn)

X = df[['cpu', 'memory', 'processes']]
y = df['cpu']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LinearRegression()
model.fit(X_train, y_train)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved as model.pkl")