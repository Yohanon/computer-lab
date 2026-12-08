n = int(input("How many students mark you want to enter: "))
marks = []
for i in range(n):
    m = int(input("Enter student mark: "))
    marks.append(m)

for i in range(len(marks)):
    if marks[i] >= 33:
        marks[i]="PASS"
    else:
        marks[i] = "FAIL"
print("Result: ", marks)
