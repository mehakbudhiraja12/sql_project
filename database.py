import os
os.system("cls")

import mysql.connector
import pandas as pd

config={
    "host":"localhost",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "student_info"
}

try:
    conn=mysql.connector.connect(**config)
    pool=conn.cursor(dictionary=True)
except Exception as err:
    print(f"error:{err}")