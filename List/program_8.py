n = int(input("How many elements you want to enter: "))
l = []
for i in range(n):
    value = int(input("Enter integer: "))
    l.append(value)

search = int(input("Enter number to search: "))

if search in l:
    for i in range(len(l)):
        if l[i] == search:
            l[i] = 0
    print("list after replacing: ", l)
else:
    print("Number not found in the list.")
