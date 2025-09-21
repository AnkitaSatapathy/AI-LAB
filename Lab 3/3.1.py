# Print the name of the student one by one.
import pandas as pd;
d = pd.read_csv('student1.csv',names=["Names"])
print(d)
dict = pd.read_csv('student2.csv',names=["Names"])
print(dict)
