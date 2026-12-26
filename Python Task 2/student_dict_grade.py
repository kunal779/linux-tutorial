student = {"vijay": 90, 
           "rahul": 85, 
           "neha": 95, 
           "anita": 88}

student.update({"sneha": 92})
print(student)

print("1. Enter a Student")
print("2. Update a Student Score")
print("3. Display a Student")

choice = int(input("Enter your choice: "))

if choice == 1:
    name = input("Enter student name: ")
    score = int(input("Enter student score: "))
    if name in student:
        print("Student already exists.")
    else:
        student[name] = score
        print("Student added successfully.")
    print(student)

elif choice == 2:
    name = input("Enter student name to update: ")
    if name in student:
        score = int(input("Enter new score: "))
        student[name] = score
        print("Student score updated successfully.")
    else:
        print("Student not found.")
    print(student)
    
elif choice == 3:
    print("Student Scores:")
    for name , score in student.items():
        print(f"{name} : {score}")
        
else:
    print("Invalid choice.")