import mysql.connector

conn = mysql.connector.connect(
  host="your-rds-endpoint",
  user="admin",
  password="YourPassword123",
  database="myapp_db"
)
print("Connected to RDS Successfully!")
