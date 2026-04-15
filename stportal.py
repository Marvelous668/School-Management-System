import re
from dbase import Database
db = Database()
db.add_db()


class StudentPortal:
    def __init__(self, student_id, student_name, student_matric_no, dept_id, level):
        self.student_id = student_id
        self.student_name = student_name
        self.student_matric_no = student_matric_no
        self.dept_id = dept_id
        self.level = level


    def validate_amount(self, amount):
        return bool(re.match(r"^\d+(\.\d{1,2})?$", amount))    


    def view_profile(self):
        print(f"""
          
                ====== PROFILE ======
                ID: {self.student_id}
                Matric number : {self.student_matric_no}
                Name: {self.student_name}
                Department ID : {self.dept_id}
                Level: {self.level} level
              
""")


    def make_payment(self):
        print("\n====== PAY TUITION  ======")
        student_id = self.student_id
        session_id = db.get_active_session_id()
        semester_id = db.get_active_semester_id()


        amount = input("enter amount to pay (#100000): ").strip()
        if not self.validate_amount(amount):
            return
        if amount != "100000":
            print("Amount must be #100000")
            return
        result = db.make_payment(student_id, session_id, semester_id)
        print(result)


    def register_courses(self):
        student_id = self.student_id
        dept_id = self.dept_id
        level = self.level
        session_id = db.get_active_session_id()
        semester_id = db.get_active_semester_id()

        status = db.check_payment_status(student_id, session_id, semester_id)
        if status != 'PAID':
            print("You must pay your school fees before registering courses.")
            return

        courses = db.get_available_courses(level, dept_id)
        if not courses:
            print("No courses available.")
            return

        print("\n====== AVAILABLE COURSES ======")
        for c in courses:
            print(f"{c[0]} - {c[1]}  {c[2]}  ({c[3]} units)")

        while True:
            choice = input("Enter course ID to register (0 to stop): ").strip()
            if choice == "0":
                break
            result = db.register_course(student_id, int(choice), session_id, semester_id)
            print(result)


    def view_registered_courses(self):
        student_id = self.student_id
        session_id = db.get_active_session_id()
        semester_id = db.get_active_semester_id()

        courses = db.get_registered_courses(student_id, session_id, semester_id)
        print("\n====== Registered Courses ======\n")
        if not courses:
            print("no courses registered yet")
            return
        for c in courses:
            print(f"{c[0]} - {c[1]}  {c[2]}  ({c[3]} units)")


    def take_assessment(self):
        student_id = self.student_id
        session_id = db.get_active_session_id()
        semester_id = db.get_active_semester_id

        courses = db.get_registered_courses(student_id, session_id, semester_id)
        if not courses:
            print("You must register courses before taking assessments.")
            return

        print("\n====== REGISTERED COURSES ======")
        for c in courses:
            print(f"{c[0]} - {c[1]}  {c[2]}  ({c[3]} units)")

        course_id = int(input("Enter course ID to take assessment: ").strip())
        question_type = input("Enter type (test/exam): ").strip().lower()
        if question_type not in ["test", "exam"]:
            print("Invalid type! Must be 'test' or 'exam'.")
            return

        questions = db.get_questions(course_id, question_type)
        if not questions:
            print(f"No {question_type} questions available for this course.")
            return

        print(f"\n====== {question_type.upper()} STARTED ======")
        score = 0
        for q in questions:
            print(f"\nQ: {q['question_text']}")
            print(f"A. {q['option_a']}")
            print(f"B. {q['option_b']}")
            print(f"C. {q['option_c']}")
            print(f"D. {q['option_d']}")
            ans = input("Your answer (A/B/C/D): ").strip().upper()

            is_correct = 1 if ans == q['correct_option'].upper() else 0
            score += is_correct

        total_score = (score / len(questions))
        print(f"{question_type.title()} completed. Score: {total_score}")

        if question_type == "test":
            test_score = total_score
            exam_score = 0
        else:
            test_score = 0
            exam_score = total_score

        total = test_score + exam_score    

        db.insert_result(student_id, course_id, test_score, exam_score, total)
        print("Result saved successfully")


    def view_results(self):
        student_id = self.student_id
        results = db.get_student_results(student_id)
        print("\n--- RESULTS ---")
        if not results:
            print("No results yet.")
            return
        for r in results:
            print(f"{r['course_code']} - {r['course_title']} | "
                  f"Test: {r['test_score']} | Exam: {r['exam_score']} | Total: {r['total_score']}")            
        

    def student_portal(self):
        while True:
            print(f"""
                  
                  ====== STUDENT DASHBOARD: {self.student_name} ======
                        1. View Profile
                        2. Make Payment
                        3. Register Courses
                        4. View Registered Courses
                        5. Take Test / Exam
                        6. View Results
                        0. Logout   

""")

            options = input("Select an option: ").strip()

            if options == "1":
                self.view_profile()
            elif options == "2":
                self.make_payment()
            elif options == "3":
                self.register_courses()
            elif options == "4":
                self.view_registered_courses()
            elif options == "5":
                self.take_assessment()
            elif options == "6":
                self.view_results()
            elif options == "0":
                print("Logging out...")
                break
            else:
                print("Invalid option")
