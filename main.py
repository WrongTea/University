from db import conn, cursor

while True:
    print("\n1. Додати студента")
    print("2. Додати курс")
    print("3. Показати студентів")
    print("4. Показати курси")
    print("5. Записати студента на курс")
    print("6. Показати студентів на курсі")
    print("7. Вийти")

    choice = input("Оберіть опцію: ")

    if choice == "1":
        name = input("Ім'я: ")
        age = input("Вік: ")
        major = input("Спеціальність: ")

        cursor.execute(
            "INSERT INTO students (name, age, major) VALUES (?, ?, ?)",
            (name, age, major)
        )
        conn.commit()
        print("Студента додано")

    elif choice == "2":
        course_name = input("Назва курсу: ")
        instructor = input("Викладач: ")

        cursor.execute(
            "INSERT INTO courses (course_name, instructor) VALUES (?, ?)",
            (course_name, instructor)
        )
        conn.commit()
        print("Курс додано")

    elif choice == "3":
        cursor.execute("SELECT * FROM students")
        print(cursor.fetchall())

    elif choice == "4":
        cursor.execute("SELECT * FROM courses")
        print(cursor.fetchall())

    elif choice == "5":
        student_id = input("ID студента: ")
        course_id = input("ID курсу: ")

        cursor.execute(
            "INSERT INTO student_courses (student_id, course_id) VALUES (?, ?)",
            (student_id, course_id)
        )
        conn.commit()
        print("Студента записано на курс")

    elif choice == "6":
        course_id = input("ID курсу: ")

        cursor.execute("""
            SELECT students.name
            FROM students
            JOIN student_courses ON students.id = student_courses.student_id
            WHERE student_courses.course_id = ?
        """, (course_id,))

        print(cursor.fetchall())

    elif choice == "7":
        break