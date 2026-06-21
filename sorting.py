import random
list= [random.randint(1,50) for i in range(10)]
print(list)
#selectionsort
for i in range(len(list)):
    for j in range(i, len(list)):
        if list[i]> list[j]:
            list[i], list[j]= list[j], list[i]
print(list)

list= [random.randint(1,50) for i in range(10)]
print(list)
#bubblesort
'''for i in range(len(list)):
    for j in range(i, len(list)):
        if list[i]> list[j]:
            list[i], list[j]= list[j], list[i]
print(list)'''