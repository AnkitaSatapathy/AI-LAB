d={1:'A',2:'B',3:'C'}
print(d)
print(d[1])
print("\n") 
#########################################
for i in d:
    print(d[i])
print("\n") 
#######################################
file=open("test.txt",'r')
dict={}
for i in file.readlines():
    dict[i.split(" ")[0]]=i.split(" ")[1].rstrip("\n")
print(dict)
print("\n") 
#######################################
import pandas as pd
d=[(1,50),(2,52),(3,60)]
df=pd.DataFrame(d,columns=['Roll','Score'])
print(df)
print("\n") 
########################################
import pandas as pd
d=pd.read_csv('data.csv',names=['Roll','score'])
print(d)