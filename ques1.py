from database import pool,conn
from gotdata import df 
import pandas as pd

print((df['major'] == 'Computer Science').sum())

