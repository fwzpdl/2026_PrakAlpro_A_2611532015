class_list = input("Enter: ").split()
submitted_list = input("Enter submitted: ").split()

all_student = set(class_list)
submitted = set(submitted_list)

not_submitted = all_student - submitted

print("Submitted: ", len(submitted), "students")
print("Not submitted", len(not_submitted), "students")

for student in all_student:
    if student not in submitted:
        print(student)
### nott