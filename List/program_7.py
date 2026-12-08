n = int(input("How many teachers name you want to enter: "))
Teachers = []
for i in range(n):
    name = input("Enter teacher name: ").strip()
    Teachers.append(name)

TeacherName = input("Enter name to search: ")

for i in range(len(Teachers)):
    if Teachers[i].lower() == TeacherName.lower():
        print(Teachers[i], "at", i)
