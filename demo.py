list=[1,2,3,4]
print(list)
print(len(list))
print(list[0])


f= open("test.txt","r")
l=[]
for i in f.readlines():
    l.append(i.split(" ")[0])
print(l)