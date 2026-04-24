from database import pool,conn
from gotdata import df

import numpy as np

perct= np.percentile(df['gpa'],90)

# print(perct)

top_stud= df[df['gpa']>=perct]

print(top_stud)