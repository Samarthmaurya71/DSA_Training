sem=int(input("Enter no of semester: "))

for i in range(1, sem+1):
    sub=int(input(f"Enter no of subjects in {i} semester: "))
    marks=list(map(int,input(f"Marks obtained in semester {i}: ").split()))
    if len(marks) != sub:
        print("Invalid input")
    else:
        print(f"Maximum mark in {i} semester: {max(marks)}")
