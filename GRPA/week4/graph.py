V = [0, 1, 2, 3, 4]
E = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (2, 3), (3, 4)]
aList = {}
for i in range(len(V)):
    aList[i] = []

for (i,j) in E :
    aList[i].append(j)   #! important line hain 


print(aList)