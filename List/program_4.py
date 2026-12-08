l = []
number = int(input("Enter the number of numbers you want to enter: "))
for i in range(number):
    _ = int(input("Enter the number: "))
    l.append(_)

while True:
    m = int(input("Please enter the lower limit: "))
    n = int(input("Please enter the Upper limit: "))
    if n>m and m>=0 and n<len(l):
        break
    print("Please enter valid limits (tip use positive index only)")
k = []
for i in range(m,n+1):
    if l[i]%2!=0:
        k.append(l[i])
print(k)
