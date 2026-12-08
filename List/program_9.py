n = int(input("How many students mark you want to enter: "))
marks = []
for i in range(n):
    m = int(input("Enter student mark: "))
    marks.append(m)

result = []
for m in marks:
    if m >= 33:
        result.append("PASS")
    else:
        result.append("FAIL")
print("Result: ", result)
