number_names = int(input("Enter the number of students: "))
number_subs = int(input("Enter the number of subjects: "))
grade_book={}
for i in range(number_names):
    name = input("Enter student name: ").strip()
    subjects = ()
    for j in range(number_subs):
        marks = int(input(f"Enter marks for {name}'s {j+1} subject: "))
        subjects += (marks ,)
    grade_book[name]=subjects

sorted_grade_book = list(grade_book.items())
average=0
for i in grade_book.values():
    average+=sum(i)
average/=len(grade_book)*number_subs

# Printing the grade book
print("\nGrade Book:")
print("Number of students :", number_names)
print("Number of subjects :", number_subs)
for name, subjects in sorted_grade_book:
    print(name, ":",end="")
    for j in subjects:
        print(j, end=" ")
    print()

print("Average marks of students: ", average)
