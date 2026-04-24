from database import pool,conn
from gotdata import df

df['email_domain'] = df['email'].str.split('@').str[1]

print(df['email_domain'].nunique())   # should be 1