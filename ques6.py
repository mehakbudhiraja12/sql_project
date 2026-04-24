from database import pool,conn
from gotdata import df

count= df.groupby('enrollmeny_year')['name'].count()
avg= df.groupby('enrollment_year')['gpa'].mean()

print(count)
print(avg)