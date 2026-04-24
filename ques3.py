from database import pool,conn
from gotdata import df

import numpy as np

gpa_values= df['gpa'].values

print("Mean: ", np.mean(gpa_values))

print("--------------------------------------")

print("Median: ",np.median(gpa_values))

print("--------------------------------------")


print("Mode: ",np.std(gpa_values))


print("--------------------------------------")
