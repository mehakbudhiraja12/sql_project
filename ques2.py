from database import pool,conn
from gotdata import df

import pandas as pd

dataf= df[(df['enrollment_year']>=2021) & (df['gpa']>3.75) ]

print(len(dataf))