def generate_report():
    print("\n===== Academic Report =====")

    try:
        with open("data/students.txt", "r") as students:
            print("\nStudents:")
            print(students.read())
    except:
        print("No student data")

    try:
        with open("data/courses.txt", "r") as courses:
            print("\nCourses:")
            print(courses.read())
    except:
        print("No course data")

    try:
        with open("data/grades.txt", "r") as grades:
            print("\nGrades:")
            print(grades.read())
    except:
        print("No grade data")