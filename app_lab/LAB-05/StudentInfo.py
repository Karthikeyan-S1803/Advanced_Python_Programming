with open("student.txt", "a") as f:
    n = int(input("Enter no of students: "))

    for i in range(n):
        roll = input("Roll no: ")
        name = input("Name: ")
        marks = input("Marks: ")

        f.write(f"{roll},{name},{marks}\n")


roll_search = input("\nEnter the roll no to search: ")

with open("student.txt", "r") as f:
    for line in f:
        line = line.strip()

        # Skip empty lines
        if not line:
            continue

        roll, name, marks = line.split(",")

        if roll == roll_search:
            print("\nStudent Found")
            print("Roll no:", roll)
            print("Name:", name)
            print("Marks:", marks)
            break
    else:
        print("Not found")
#(❁´◡`❁)(●'◡'●)╰(*°▽°*)╯
print("Successfully Saved")
