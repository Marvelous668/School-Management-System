from dbase import Database
db = Database()
db.add_db()
import re

class AdminPortal:
    def __init__(self):
        pass

    def validate_unit(self, unit):
        return bool(re.match(r"^[0-9]+$", unit))

    def manage_faculties(self):
        print("\n====== ADD FACULTY ======")
        faculty_name = input("Enter faculty name: ").strip().title()
        if not faculty_name:
            print("faculty name cannot be empty")
            return
        db.add_faculty(faculty_name)
        print("faculty added successfully")
        


    def manage_departments(self):
        print("\n====== ADD DEPARTMENT ======")
        dept_name = input("Enter department name: ").strip().title()
        if not dept_name:
            print("Deparment name cannot be empty: ")
            return
        db.get_all_faculties()
        faculty_id = input("enter faculty ID: ").strip()
        if not faculty_id:
            print("faculty ID cannot be empty")
            return
        db.add_department(dept_name, faculty_id)
        print("deparment added successfully")
        


    def manage_courses(self):
        print("\n====== ADD COURSE ======")
        course_code = input("Enter Course Code: ").strip().upper()
        course_title = input("Enter Course Title: ").strip().title()
        unit = input("Enter the course unit: ")
        dept_id = input("Enter Department ID: ").strip()
        level = input("Enter Level (e.g., 100, 200): ").strip()
        semester_id = input("Enter Semester ID:").strip()
        lecturer_id = input("Enter Lecturer ID: ").strip()           
        if not all([course_code, course_title, unit, dept_id, level, semester_id, lecturer_id]):
            print("All fields are required.")
            return
        if not self.validate_unit(unit):
            print("invalid unit")
            return
        db.add_course(course_code, course_title, unit, dept_id, level, semester_id, lecturer_id)
        print("course added successfully")
        


    def manage_sessions(self):
        session_name = input("Enter session e.g(2024/2025): ").strip()
        if not session_name:
            print("session name cannot be empty")
            return
        db.add_session(session_name)
        print("session added successfully")
        


    def manage_semesters(self):
        semester_name = input("Enter semester name: ").strip().title()
        if not semester_name:
            print("semester name cannot be empty")
            return
        db.get_active_session()
        session_id = input("Enter session ID: ")
        if not session_id:
            print("session id cannot be empty")
            return
        db.add_semester(semester_name, session_id)
        print("semester added successfully")
        

    
    def view_all_students(self):
        print("\n====== ALL STUDENTS ======")
        students = db.get_all_students()
        if not students:
            print("No student found")
            return
        for student in students:
            print(f"ID: {student[0]}, Matric no.: {student[1]}, Name: {[2]}, Dept ID:{student[3]}, Level: {student[4]}")
            


    def view_all_lecturers(self):
        print("\n====== ALL LECTURERS ======")
        lecturers = db.get_all_lecturers()
        if not lecturers:
            print("NO lecturer found")
            return
        for lecturer in lecturers:
            print(f"ID: {lecturer[0]}, Staff ID: {lecturer[1]}, Name: {lecturer[2]}, Dept ID: {lecturer[3]}")
            return

    def check_students_result(self):
        print("\n====== VIEW RESULTS ======")
        matric_no = input("Enter student Matric number: ").strip()
        results = db.get_results(matric_no)
        if not results:
            print("no result found for this student")
            return
        print(f"\nResults for {matric_no}:")
        for result in results:
            print(f"{result[0]} - {result[1]} | Test: {result[2]} | Exam: {result[3]} | Total: {result[4]}")
        

        
    def admin_portal(self):
        while True:
            print("""
                    
                    ====== ADMIN DASHBOARD ======
                        1. Add Faculty
                        2. Add Department
                        3. Add Course
                        4. Add Session
                        5. Add Semester
                        6. view All Lecturers
                        7. view All Students
                        8. Check Students Results
                        0. Logout
                    
    """)
            options = input("Select an option (0-9): ")
            if options == "1":
                self.manage_faculties()
            elif options == "2":
                self.manage_departments()
            elif options == "3":
                self.manage_courses()
            elif options == "4":
                self.manage_sessions()
            elif options == "5":
                self.manage_semesters()
            elif options == "6":
                self.view_all_lecturers()
            elif options == "7":
                self.view_all_students()
            elif options == "8":
                self.check_students_result()
            elif options == "0":
                print("logging out....")
                break
            else:
                print("Invalid option")





        



        