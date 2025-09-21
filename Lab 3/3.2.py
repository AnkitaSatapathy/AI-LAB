# 2. Sort all the name of the student in two student list.
import pandas as pd
d = pd.read_csv('student1.csv',names=["Names"])
dict = pd.read_csv('student2.csv',names=["Names"])
d_sorted = d.sort_values(by='Names')
dict_sorted = dict.sort_values(by='Names')
print(d_sorted)
print(dict_sorted)