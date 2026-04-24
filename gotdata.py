from database import pool,conn
import pandas as pd
try:
    sql='SELECT * FROM students'
    pool.execute(sql)
    data=pool.fetchall()
    df=pd.DataFrame(data)
    print(df)
except Exception as err:
    print(f"error:{err}")