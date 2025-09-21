# 3. Count how many times 'PRIYANSHU' and 'HIMANSHU' present in the first student list.
import pandas as pd;
d = pd.read_csv('student1.csv',names=["Names"])
priyanshu_count = (d['Names'] == 'PRIYANSHU').sum()
himanshu_count = (d['Names'] == 'HIMANSHU').sum()
print("\nOccurrences in Student List 1:")
print("PRIYANSHU:", priyanshu_count)
print("HIMANSHU:", himanshu_count)