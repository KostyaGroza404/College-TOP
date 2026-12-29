import random

def ranrange(min, max):
    N = random.randint(min, max)
    return N

def ranlist(min, max, much):
    list = []
    for i in range(much):
        N = random.randint(min, max)
        list.append(N)
    return(list)

def mixlist(list):
    list2 = list.copy()
    list_shuf = []
    while len(list2) > 0:
        num = random.randint(0, len(list2)-1)
        list_shuf.append(list2[-1 * num])
        list2.pop(-1 * num)
        print(list_shuf, list2)
    #print(list_shuf, list2)
    return list_shuf

list5 = [90, 9, 10, 11, 'boob', 'py', 0, 101]
mixlist(list5)