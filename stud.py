def calculate_grade(avg):
    if 90 <= avg <= 100:
        return "S"
    elif 80 <= avg < 90:
        return "A"
    elif 65 <= avg < 80:
        return "B"
    elif 50 <= avg < 65:
        return "C"
    elif 40 <= avg < 50:
        return "D"
    else:
        return "F"


def main():
    name = input("Enter student name: ")
    dept = input("Enter department: ")
    semester = input("Enter semester: ")

    m1 = float(input("Enter marks in Subject 1: "))
    m2 = float(input("Enter marks in Subject 2: "))
    m3 = float(input("Enter marks in Subject 3: "))

    avg = (m1 + m2 + m3) / 3
    grade = calculate_grade(avg)

    print("\n--- Student Report ---")
    print(f"Name       : {name}")
    print(f"Department : {dept}")
    print(f"Semester   : {semester}")
    print(f"Average    : {avg:.2f}")
    print(f"Grade      : {grade}")


if __name__ == "__main__":
    main()
