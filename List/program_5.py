n = int(input("Please enter how many number you want to enter: "))
l=[]
for i in range(n):
  _=int(input("Enter the number: "))
  l.append(_)
n = int(input("Please n: "))
l_new=[]
for i in l:
  _=n-i
  if _ > 0:
    l_new.append(_)
print("New list: ",l_new)
print("Number of elements in new list: ",len(l_new))
print("Number of elements removed from the list: ",len(l)-len(l_new))
print("Sum of elements of new list: ",sum(l_new))
