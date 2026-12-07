print("Homework")
task = input("Choose task from Homework")
def NumInput():
    while True:
        try:
            i = int(input("Input a number: "))
            return i
            print(i)
        except ValueError:
            print("Entered not a valid number")
        

if task == "1":
    x = NumInput()
    y = NumInput()
    answer = x**y
    print("x^y = ",answer)
elif task == "2":
    ammount = 0
    for i in range(100, 1000):
        countIN = 0
        listN = list(str(i))
        if listN.count(listN[0]) > 1:
            countIN += 1
        if listN.count(listN[1]) > 1:
            countIN += 1
        if listN.count(listN[2]) > 1:
            countIN += 1
        if countIN > 1:
            ammount += 1
    print(ammount)
    #KILL ME BRUH
elif task == "3":
    ammount = 0
    for i in range(100, 10000):
        countIN = 0
        listN = list(str(i))
        if listN.count(listN[0]) == 1:
            if listN.count(listN[1]) == 1:
                if listN.count(listN[2]) == 1:
                    if len(listN) > 3:
                        if listN.count(listN[3]) == 1:
                            ammount += 1
                        else:
                            pass
                    else:
                        ammount += 1
    print(ammount)
elif task == "4":
    N = NumInput()
    listN = list(str(N))
    list_n = []
    for i in range(len(listN)):
        if listN[i] != "3" and listN[i] != "6":
            list_n.append(listN[i])
        else:
            pass
    NUM = "".join(list_n)
    print(NUM)
else:
    print("unknown task")