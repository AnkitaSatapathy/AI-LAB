# 5. Remove the duplicate valuse present in student list.
import pandas as pd;
d = pd.read_csv('student1.csv',names=["Names"])
dict = pd.read_csv('student2.csv',names=["Names"])
merged_student_list = pd.concat([d, dict], ignore_index=True)
unique_student_list = merged_student_list.drop_duplicates()
print("\nUnique Student List (Duplicates Removed):")
print(unique_student_list)
