#Задание 1
def BillGates():
    print("\"Don't compare yourself with anyone in this world...\nif you do so, you are insulting yourself.\"\n\t\t\t\t\t  Bill Gates")
#задание 2
def RangeEvens(n1, n2):
    for i in range(n1+1, n2):
        if i % 2 == 0:
            print(i)
        else:
            pass
#задание 3
def SquareDraw(l, sym, full):
    empty = " "
    if full == True:
        for i in range(l):
            print(sym*l)
    else:
        if l > 2:
            print(sym*l)
            for i in range(l-2):
                print(sym+empty*(l-2)+sym)
            print(sym*l)
        else:
            for i in range(l):
                print(sym*l)
#Задание 4
def MiniFunc(n1,n2,n3,n4,n5):
    listF = []
    listF.append(n1)
    listF.append(n2)
    listF.append(n3)
    listF.append(n4)
    listF.append(n5)
    mini = min(listF)
    print(mini)
    return mini