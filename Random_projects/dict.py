d={}
s=0
for i in range (5):
    roll_nummber = int(input("Enter your roll number: "))
    names=input("Enter your name: ")
    marks = int(input("Enter your marks: "))
    d[roll_nummber] = [names,marks]
print("Dictonary: ",d)
l=d.values()
s=l[0][1] + l[1][1] + l [2][1]  + l [3][1] + l[4][1]
print("Sum of the marks",s)
