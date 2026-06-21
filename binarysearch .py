import random
list= [random.randint(1,50) for i in range(10)]
print(list)
list.append(43)
list.sort()
print(list)

def binary_search(array, low, high, key):
    mid= (low+ high)//2
    print(mid)
    if low<= high:
        if list[mid] == key:
            print('Value found')
            return mid
        elif list[mid]< key:
            return binary_search(array, mid+ 1, high, key)
        else:
            return binary_search(array, low, mid-1, key)
    else:
        return -1

key= 43
found= binary_search(list, 0, 10, key)
print (found)