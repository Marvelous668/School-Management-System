import re
import random
import getpass
import time
from dbase import Database
from adportal import AdminPortal
from lecportal import LecturerPortal
from stportal import StudentPortal
ad = AdminPortal()
db = Database()




class SchPortal:
    def __init__(self):
        self.current_user = None


    def generate_matric_no(self):
        year = "25"
        unique_id = str(random.randint(1, 999)).zfill(3)
        return f"STU{year}{unique_id}"
    

    def generate_staff_id(self):
        year = "25"
        unique_id = str(random.randint(1, 999)).zfill(3)
        return f"STF{year}{unique_id}"
    
    
    def validate_fullname(self, fullname):
        return bool(re.match(r"^[A-Za-z ]+$", fullname))
    

    def validate_email(self, email):
        return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email))
    

    def validate_level(self, level):
        return bool(re.match(r"^(100|200|300|400|500)$", level))
    

    def validate_dept_id(self, dept_id):
        return bool(re.match(r"^[0-9]+$", dept_id))
    

    def students_register(self):
        fullname = input("Enter your fullname: ").title().strip()
        email = input("Enter your email: ").lower().strip()
        dept_id = input("Enter your Department ID: ")
        level = input("Enter your level (100, 200, 300, 400, 500): ")
        password = getpass.getpass("Enter password: ").strip()
        confirm_password = getpass.getpass("confirm password: ").strip()
        
        if not self.validate_fullname(fullname):
            print("Invalid name")
            return
        if not self.validate_email(email):
            print("Invalid email")
            return
        if not self.validate_dept_id(dept_id):
            print("Invalid Department ID")
        if not self.validate_level(level):
            print("Invalid level")
            return
        if password != confirm_password:
            print("Password must match")
            return
        if db.email_exists_students(email):
            print("Email already registered. Please login instead")
            return
        
        matric_no = self.generate_matric_no()
        db.register_students(matric_no, fullname, email, password, dept_id, level)
        print(f"Registered successfully. Your matric number is {matric_no}")


    def lecturers_register(self):
        fullname = input("Enter your fullname: ").title().strip()
        email = input("Enter your email: ").lower().strip()
        dept_id = input("Enter your Department ID: ")
        password = getpass.getpass("Enter password: ").strip()
        confirm_password = getpass.getpass("confirm password: ").strip()
        
        if not self.validate_fullname(fullname):
            print("Invalid name")
            return
        if not self.validate_email(email):
            print("Invalid email")
            return
        if not self.validate_dept_id(dept_id):
            print("Invalid Department ID")
        if password != confirm_password:
            print("Password must match")
            return
        if db.email_exists_lecturers(email):
            print("Email already registered. Please login instead")
            return
        
        staff_id = self.generate_staff_id()
        db.register_lecturers(staff_id, fullname, email, password, dept_id)
        print(f"Registered successfully. Your Staff ID is {staff_id}")


    def students_login(self):
        attempts = 0
        while attempts < 3:
            matric_no = input("Enter your matric number: ").upper().strip()
            password = getpass.getpass("Enter your password: ").strip()

            student = db.login_students(matric_no, password)
            if student:
                print(f"\nWelcome, {student[2]}\n")
                self.current_user = matric_no
                student_name = student[2]
                student_id = student[0]
                student_matric_no = student[1]
                dept_id = student[5]
                level = student[6]
                st = StudentPortal(student_id, student_name, student_matric_no, dept_id, level)
                st.student_portal()
                return
            else:
                attempts += 1
                remaining = 3 - attempts 
                print(f"Invalid credentials. You have {remaining} attempt(s) left.\n")
                if attempts == 3:
                    print("Too many failed attempts. Retry after 5 seconds.\n")
                    for i in range(5, 1, -1):
                        print(f"Retrying in {i}.....", end="\r")
                        time.sleep(1)    
                    print("\nYou can now try again.\n")
                    attempts = 0
                    return None 


    def lecturers_login(self):
        attempts = 0
        while attempts < 3:
            staff_id = input("Enter your Staff ID: ").upper().strip()
            password = getpass.getpass("Enter your password: ").strip()

            lecturer = db.login_lecturers(staff_id, password)
            if lecturer:
                print(f"\nWelcome, {lecturer[2]}\n")
                self.current_user = staff_id
                lecturer_name = lecturer[2]
                lecturer_id = lecturer[0]
                lt = LecturerPortal(lecturer_id, lecturer_name)
                lt.lecturer_portal()
                return
            else:
                attempts += 1
                remaining = 3 - attempts 
                print(f"Invalid credentials. You have {remaining} attempt(s) left.\n")
                if attempts == 3:
                    print("Too many failed attempts. Retry after 5 seconds.\n")
                    for i in range(5, 1, -1):
                        print(f"Retrying in {i}.....", end="\r")
                        time.sleep(1)    
                    print("\nYou can now try again.\n")
                    attempts = 0
                    return None 


    def admins_login(self):
        attempts = 0
        while attempts < 3:
            username = getpass.getpass("Enter your username: ").upper().strip()
            password = getpass.getpass("Enter your password: ").strip()

            admin = db.login_admins(username, password)
            if admin:
                print(f"\nWelcome, {admin[3]}\n")
                self.current_user = username
                ad.admin_portal()
                return
            else:
                attempts += 1
                remaining = 3 - attempts 
                print(f"Invalid credentials. You have {remaining} attempt(s) left.\n")
                if attempts == 3:
                    print("Too many failed attempts. Retry after 5 seconds.\n")
                    for i in range(5, 1, -1):
                        print(f"Retrying in {i}.....", end="\r")
                        time.sleep(1)    
                    print("\nYou can now try again.\n")
                    attempts = 0
                    return None

def main():
    sch = SchPortal()
    while True:
        print("""
                
                ====== SCHOOL PORTAL ======
                    1. Register Student
                    2. Register Lecturer
                    3. Login Student
                    4. Login lecturer
                    5. Login Admin
                    0. Exit

""")
        options = input(" Select an option (0-5): ")
        if options == "1":
            sch.students_register()
        elif options == "2":
            sch.lecturers_register()
        elif options == "3":
            sch.students_login()
        elif options == "4":
            sch.lecturers_login()
        elif options == "5":
            sch.admins_login()
        elif options == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid input")




if __name__ == "__main__":
    db.add_db()
    main()                                            


    

