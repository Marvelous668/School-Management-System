from dbase import Database
db = Database()
db.add_db()


class LecturerPortal:
    def __init__(self, lecturer_id, lecturer_name):
        self.lecturer_id = lecturer_id
        self.lecturer_name = lecturer_name
    
    
    def view_assigned_courses(self):
        courses = db.get_assigned_courses(self.lecturer_id)
        if not courses:
            print("\nNo assigned courses.")
            return
        print("\nAssigned Courses:")
        for course in courses:
            print(f"{course[0]}. {course[1]} - {course[2]}")


    def view_students_in_course(self):
        self.view_assigned_courses()
        course_id = input("\nEnter Course ID to view students: ")
        students = db.get_students_in_course(course_id)
        if not students:
            print("No students registered.")
            return
        print("\nRegistered Students:")
        for student in students:
            print(f"{student[1]} - {student[2]}")


    def add_or_update_results(self):
        self.view_assigned_courses()
        course_id = input("\nEnter Course ID: ")
        matric_no = input("Enter Student Matric No: ")
        test = float(input("Enter Test Score (0-40): "))
        exam = float(input("Enter Exam Score (0-60): "))

        student = db.get_student_id_by_matric_no(matric_no)
        if not student:
            print("Student not found.")
            return

        student_id = student[0]
        total = test + exam
        existing = db.check_existing_result(student_id, course_id)

        if existing:
            db.update_result(test, exam, total, existing[0])
            print("Result updated successfully.")
        else:
            db.insert_result(student_id, course_id, test, exam, total)
            print("Result added successfully.")


    def upload_questions(self):
        print("\nUpload Question")
        course_id = input("Enter course ID: ")
        question_type = input("Enter question type (test/exam): ").lower()
        question_text = input("Enter question text: ")
        option_a = input("Option A: ")
        option_b = input("Option B: ")
        option_c = input("Option C: ")
        option_d = input("Option D: ")
        correct_option = input("Enter correct option (A/B/C/D): ").upper()

        db.insert_question(
            course_id,
            self.lecturer_id,  
            question_type,
            question_text,
            option_a, option_b, option_c, option_d, correct_option
)
        print("questions uploaded successfully")        



    def lecturer_portal(self):
        while True:
            print(f"""
                     
                    ====== LECTURER DASHBOARD ({self.lecturer_name})======
                        1. View Assigned Courses
                        2. View Students in a Course
                        3. Add/Update Students Result
                        4. Upload Questions for a Course
                        0. Logout

""")
            options = input("Select an option (0-4): ")
            if options == "1":
                self.view_assigned_courses()
            elif options == "2":
                self.view_students_in_course()
            elif options == "3":
                self.add_or_update_results()
            elif options == "4":
                self.upload_questions()
            elif options == "0":
                print("logging out....") 
                break
            else:
                print("Invalid option")

