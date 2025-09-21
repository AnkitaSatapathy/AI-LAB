# 4. Merge the two student list.
import pandas as pd;
d = pd.read_csv('student1.csv',names=["Names"])
dict = pd.read_csv('student2.csv',names=["Names"])
merged_student_list = pd.concat([d, dict], ignore_index=True)
print("\nMerged Student List:")
print(merged_student_list)