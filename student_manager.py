student ={}

while True:
    print("\n---STUDENT MANAGER APP---")
    print("1.ADD STUDENT")
    print("2.VIEW STUDENTS")
    print("3.CHECK RESULT")
    print("4.EXIT")

    choice = input("Enter your choice: ")

    #Add student
    if choice=="1":
        name = input("Enter student name :")
        marks = int(input("Enter marks : "))
        student[name]= marks
        print(f"{name} Successfully Added!")

    elif choice == "2":
        if not student :
            print("No student found!")
        else:
            for name,marks in student.items():
                print(name,":",marks)

    #check result
    elif choice =="3":
        name = input("Enter student name:")

        if name in student:
            marks = student[name]

            if marks>=40:
                print("PASS")
            else:
                print("FAIL")
        else:
            print("Student not found!")

    
    #exit
    elif choice=="4":
        print("Exiting...")
        break

    else:
        print("In-valid input")