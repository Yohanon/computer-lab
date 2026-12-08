while True:
    m = int(input("Please enter the lower limit: "))
    n = int(input("Please enter the Upper limit: "))
    if n>m :
        break
    print("Lower limit should be lower than upper limit")
k = []
if m%2==0:
    m=m+1
for i in range(m,n+1,2):
    k.append(i)
print(k)
