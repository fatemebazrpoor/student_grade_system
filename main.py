def is_valid_count(count):
    try:
        count = int(count)
        if count > 0:
            return True
        else:
            print("ERROR: Number of students must be greater than zero.")
            return False
    except ValueError:
        print("ERROR: Invalid input. Please enter an integer.")
        return False

def is_valid_name(name):
    if name and name.isalpha():
        return True
    else:
        print("ERROR: Invalid input.")
        return False
    
def is_valid_grade(grade):
    try:
        grade = float(grade)
        if 0 <= grade <= 20:
            return True
        else:
            print("ERROR: 0 <= Grade <= 20")
            return False
    except ValueError:
        print("ERROR: Invalid input. please enter a number.")
        return False
    
def get_student_count():
    while True:
        count = input("How many students do ypu have? ")
        if is_valid_count(count):
            count = int(count)
            return count
        
def get_student_name():
    while True:
        name = input("Student name: ").strip()
        if is_valid_name(name):
            return name
            
def get_grade():
    while True:
        grade = input("Student grade: ")
        if is_valid_grade(grade):
            grade = float(grade)
            return grade
            
def get_status(grade):
    grade = float(grade)
    if grade >= 18:
        return "Excellent"
    elif grade >= 15:
        return "Good"
    elif grade >= 10:
        return "Passed"
    else:
        return "Failed"
    
def main():
    students = []
    grades = []
    passed = 0
    failed = 0
    count = get_student_count()
    for i in range(count):
        name = get_student_name()
        grade = get_grade()
        status = get_status(grade)
        print(status)
        students.append({
            "name": name,
            "grade": grade,
            "status": status
        })
    for student in students:
        grades.append(student["grade"])
    average = sum(grades)/ len(grades)
    maximum = max(grades)
    minimum = min(grades)
    for i in grades:
        if i >= 10:
            passed += 1
        else:
            failed += 1
    print(f"\nTotal students: {count}")
    print(f"Avrage grade: {average}")
    print(f"Highest grade: {maximum}")
    print(f"Lowest grade: {minimum}")
    print(f"Number of passed students: {passed}")
    print(f"Number of failed students: {failed}")

if __name__ == "__main__":
    main()
        