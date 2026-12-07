#Homework

#Task 1
def ListMin(list = []):
    x = min(list)
    mini = list.index(x)
    #print(mini)
    return mini
#task 2
def ListSort(X):
    listX = X.split()
    listEND = []
    for char in listX:
        listEND.append(int(char))
    listEND.sort()
    for num in range(len(listEND)):
        listEND[num] = str(listEND[num])
    NUM = " ".join(listEND)
    #print(NUM)
    return NUM
#ЗА шо т-т
