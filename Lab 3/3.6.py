# 6. Print all the names starting with H in both the files.
import pandas as pd
d = pd.read_csv('student1.csv',names=["Names"])
dict = pd.read_csv('student2.csv',names=["Names"])
d1= d[d["Names"].str.startswith('H',na=False)]
d2 = dict[dict["Names"].str.startswith('H',na=False)]
print(d1) 
print(d2)
