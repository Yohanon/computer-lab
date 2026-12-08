n = int(input("How many elements you want to enter: "))
L = []
for i in range(n):
    value = int(input("Enter integer: "))
    L.append(value)

search = int(input("Enter number to search: "))

if search in L:
    for i in range(len(L)):
        if L[i] == search:
            L[i] = 0
    print("list after replacing: ", L)
else:
    print("Number not found in the list.")
