import pymysql as pyms
from dotenv import load_dotenv
import os

load_dotenv()

class Database:
    def __init__(self):
        self.my_con = pyms.connect(
            host = os.getenv("db_host"),
            user = os.getenv("db_user"),
            password = os.getenv("db_password")
)
        self.mycursor = self.my_con.cursor()
        print("connection successful")


    def create_db(self):
        my_query = "CREATE DATABASE IF NOT EXISTS school_management_db"
        self.mycursor.execute(my_query)
        print("database created successfully")


    def add_db(self):
        my_query = "USE school_management_db"
        self.mycursor.execute(my_query)
        print("database added succesfully")


    def create_tables(self):
        #faculties table
        self.mycursor.execute("""
                              
                        CREATE TABLE IF NOT EXISTS faculties(
                            faculty_id INT AUTO_INCREMENT PRIMARY KEY,
                            faculty_name VARCHAR(100) UNIQUE NOT NULL
        )
""")
        print("faculties table created succesfully")
        
        #Departments table
        self.mycursor.execute("""

                        CREATE TABLE IF NOT EXISTS departments(
                            dept_id INT AUTO_INCREMENT PRIMARY KEY,
                            dept_name VARCHAR(100) UNIQUE NOT NULL,
                            faculty_id INT,
                            FOREIGN KEY (faculty_id) REFERENCES faculties(faculty_id) 
                              ON DELETE CASCADE
        )                    
""")
        print("departments table created succesfully")

        #students Table
        self.mycursor.execute("""
                      
                        CREATE TABLE IF NOT EXISTS students(
                            student_id INT AUTO_INCREMENT PRIMARY KEY,
                            matric_no VARCHAR(20) UNIQUE NOT NULL,
                            fullname VARCHAR(100) NOT NULL,
                            email VARCHAR(100) UNIQUE NOT NULL,
                            password VARCHAR(255) NOT NULL,
                            dept_id INT,
                            level ENUM('100','200','300','400','500') DEFAULT '100',
                            status ENUM('Active','Inactive') DEFAULT 'Active',
                            FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
                                ON DELETE SET NULL 
        )
""")
        print("students table created successfully")

        #lecturers table
        self.mycursor.execute("""
                        
                        CREATE TABLE IF NOT EXISTS lecturers(
                            lecturer_id INT AUTO_INCREMENT PRIMARY KEY,
                            staff_id VARCHAR(20) UNIQUE NOT NULL,
                            fullname VARCHAR(100) NOT NULL,
                            email VARCHAR(100) UNIQUE NOT NULL,
                            password VARCHAR(255) NOT NULL,
                            dept_id INT,
                            FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
                                ON DELETE SET NULL
        ) 
""")
        print("lecturers table created successfully")

        #Admins Table
        self.mycursor.execute("""

                        CREATE TABLE IF NOT EXISTS admins(
                            admin_id INT AUTO_INCREMENT PRIMARY KEY,
                            username VARCHAR(50) UNIQUE NOT NULL,
                            password VARCHAR(255) NOT NULL,
                            role ENUM('SuperAdmin','ICT','Bursary','Exams') DEFAULT 'SuperAdmin' 
        )
""")
        print("admins table created successfully")

        # Sessions Table
        self.mycursor.execute("""
                              
                        CREATE TABLE IF NOT EXISTS sessions (
                            session_id INT AUTO_INCREMENT PRIMARY KEY,
                            session_name VARCHAR(20) UNIQUE NOT NULL,
                            is_active BOOLEAN DEFAULT FALSE
        )
""")
        print("sessions table created successfully")

        # Semesters Table
        self.mycursor.execute("""
                              
                        CREATE TABLE IF NOT EXISTS semesters (
                            semester_id INT AUTO_INCREMENT PRIMARY KEY,
                            semester_name ENUM('Rain','Harmattan') NOT NULL,
                            session_id INT,
                            is_active BOOLEAN DEFAULT FALSE,
                            FOREIGN KEY (session_id) REFERENCES sessions(session_id)
                                ON DELETE CASCADE
        )
""")
        print("semesters table created successfully")

        # Courses Table
        self.mycursor.execute("""
                              
                        CREATE TABLE IF NOT EXISTS courses (
                            course_id INT AUTO_INCREMENT PRIMARY KEY,
                            course_code VARCHAR(10) UNIQUE NOT NULL,
                            course_title VARCHAR(100) NOT NULL,
                            unit INT NOT NULL,
                            dept_id INT,
                            level ENUM('100','200','300','400','500') DEFAULT '100',
                            semester_id INT,
                            lecturer_id INT,
                            FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
                                ON DELETE CASCADE,
                            FOREIGN KEY (semester_id) REFERENCES semesters(semester_id)
                                ON DELETE CASCADE,
                            FOREIGN KEY (lecturer_id) REFERENCES lecturers(lecturer_id)
                                ON DELETE SET NULL
        )
""")
        print("courses table created successfully")

        # Payments Table
        self.mycursor.execute("""
                              
                        CREATE TABLE IF NOT EXISTS payments (
                            payment_id INT AUTO_INCREMENT PRIMARY KEY,
                            student_id INT,
                            session_id INT,
                            semester_id INT,
                            payment_status ENUM('PAID','NOT PAID') DEFAULT 'NOT PAID',
                            payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                            FOREIGN KEY (student_id) REFERENCES students(student_id)
                                ON DELETE CASCADE,
                            FOREIGN KEY (session_id) REFERENCES sessions(session_id)
                                ON DELETE CASCADE,
                            FOREIGN KEY (semester_id) REFERENCES semesters(semester_id)
                                ON DELETE CASCADE
        )
""")
        print("payments table created successfully")

        # Course Registrations Table
        self.mycursor.execute("""
                              
                        CREATE TABLE IF NOT EXISTS course_registrations (
                            reg_id INT AUTO_INCREMENT PRIMARY KEY,
                            student_id INT,
                            course_id INT,
                            session_id INT,
                            semester_id INT,
                            date_registered TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                            FOREIGN KEY (student_id) REFERENCES students(student_id)
                                ON DELETE CASCADE,
                            FOREIGN KEY (course_id) REFERENCES courses(course_id)
                                ON DELETE CASCADE,
                            FOREIGN KEY (session_id) REFERENCES sessions(session_id)
                                ON DELETE CASCADE,
                            FOREIGN KEY (semester_id) REFERENCES semesters(semester_id)
                                ON DELETE CASCADE
        )
""")
        print("course registration table created successfully")

        # Questions Table
        self.mycursor.execute("""
                              
                        CREATE TABLE IF NOT EXISTS questions (
                            question_id INT AUTO_INCREMENT PRIMARY KEY,
                            course_id INT,
                            lecturer_id INT,
                            question_type ENUM('test', 'exam') NOT NULL,
                            question_text TEXT NOT NULL,
                            option_a VARCHAR(255),
                            option_b VARCHAR(255),
                            option_c VARCHAR(255),
                            option_d VARCHAR(255),
                            correct_option CHAR(1),
                            FOREIGN KEY (course_id) REFERENCES courses(course_id)
                                ON DELETE CASCADE,
                            FOREIGN KEY (lecturer_id) REFERENCES lecturers(lecturer_id) 
                                ON DELETE SET NULL
        )
""")
        print("questions table successfully created")

        # Results Table
        self.mycursor.execute("""
                              
                CREATE TABLE IF NOT EXISTS results (
                    result_id INT AUTO_INCREMENT PRIMARY KEY,
                    student_id INT,
                    course_id INT,
                    session_id INT,
                    semester_id INT,
                    test_score DECIMAL(5,2) DEFAULT 0,
                    exam_score DECIMAL(5,2) DEFAULT 0,
                    total_score DECIMAL(5,2) DEFAULT 0,
                    grade CHAR(2),
                    gp FLOAT DEFAULT 0,
                    FOREIGN KEY (student_id) REFERENCES students(student_id)
                        ON DELETE CASCADE,
                    FOREIGN KEY (course_id) REFERENCES courses(course_id)
                        ON DELETE CASCADE,
                    FOREIGN KEY (session_id) REFERENCES sessions(session_id)
                        ON DELETE CASCADE,
                    FOREIGN KEY (semester_id) REFERENCES semesters(semester_id)
                        ON DELETE CASCADE
        )
""")
        print("results table created successfully")


    def register_students(self, matric_no, fullname, email, password, dept_id, level ):
        my_query = """ INSERT INTO students(matric_no, fullname, email, password, dept_id, level)
                       VALUES(%s, %s, %s, %s, %s, %s)  """        
        self.mycursor.execute(my_query, (matric_no, fullname, email, password, dept_id, level))
        self.my_con.commit()


    def register_lecturers(self, staff_id, fullname, email, password, dept_id):
        my_query = """INSERT INTO lecturers(staff_id, fullname, email, password, dept_id)
                      VALUES(%s, %s, %s, %s, %s)"""
        self.mycursor.execute(my_query, (staff_id, fullname, email, password, dept_id))
        self.my_con.commit()


    def email_exists_students(self, email):
        my_query = "SELECT * FROM students WHERE email = %s"
        self.mycursor.execute(my_query, (email))
        return self.mycursor.fetchone() is not None


    def email_exists_lecturers(self, email):
        my_query = "SELECT * FROM lecturers WHERE email = %s"
        self.mycursor.execute(my_query, (email))
        return self.mycursor.fetchone() is not None    


    def login_students(self, matric_no, password):
        my_query = "SELECT * FROM students WHERE matric_no = %s AND password = %s"
        self.mycursor.execute(my_query, (matric_no, password))
        return self.mycursor.fetchone()


    def login_lecturers(self, staff_id, password):
        my_query = "SELECT * FROM lecturers WHERE staff_id = %s AND password = %s"
        self.mycursor.execute(my_query, (staff_id, password))
        return self.mycursor.fetchone()


    def login_admins(self, username, password):
        my_query = "SELECT * FROM admins WHERE username = %s AND password = %s"
        self.mycursor.execute(my_query, (username, password))
        return self.mycursor.fetchone()


    def add_faculty(self, faculty_name):
        my_query = "INSERT INTO faculties (faculty_name) VALUES (%s)"
        self.mycursor.execute(my_query, (faculty_name))
        self.my_con.commit()


    def get_all_faculties(self):
        my_query = "SELECT faculty_id, faculty_name FROM  faculties"
        self.mycursor.execute(my_query)
        return self.mycursor.fetchall()
    

    def add_department(self, dept_name, faculty_id):
        my_query = "INSERT INTO departments (dept_name, faculty_id) VALUES (%s, %s)"
        self.mycursor.execute(my_query, (dept_name, faculty_id))
        self.my_con.commit()


    def get_all_departments(self):
        my_query = "SELECT dept_id, dept_name, faculty_id FROM departments"
        self.mycursor.execute(my_query)
        return self.mycursor.fetchall()


    def get_all_lecturers(self):
        my_query = "SELECT lecturer_id, staff_id, fullname, dept_id FROM lecturers"
        self.mycursor.execute(my_query)
        return self.mycursor.fetchall()


    def add_course(self, course_code, course_title, unit, dept_id, level, semester_id, lecturer_id):
        my_query = """
                INSERT INTO courses (course_code, course_title, unit, dept_id, level, semester_id, lecturer_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s) """
        self.mycursor.execute(my_query, (course_code, course_title, unit, dept_id, level, semester_id, lecturer_id))
        self.my_con.commit()


    def get_all_courses(self):
        my_query = "SELECT course_id, course_code, course_title, dept_id, level, semester FROM courses"
        self.mycursor.execute(my_query)
        return self.mycursor.fetchall()
    

    def deactivate_all_sessions(self):
        my_query = "UPDATE sessions SET is_active = FALSE"
        self.mycursor.execute(my_query)
        self.my_con.commit()


    def add_session(self, session_name):
        self.deactivate_all_sessions()
        my_query = "INSERT INTO sessions (session_name, is_active) VALUES (%s, TRUE)"
        self.mycursor.execute(my_query, (session_name,))
        self.my_con.commit()


    def get_active_session(self):
        my_query = "SELECT session_id, session_name FROM sessions WHERE is_active = %s"
        val = "TRUE"
        self.mycursor.execute(my_query, val)
        return self.mycursor.fetchall()    


    def deactivate_all_semesters(self):
        my_query = "UPDATE semesters SET is_active = FALSE"
        self.mycursor.execute(my_query)
        self.my_con.commit()


    def add_semester(self, semester_name, session_id):
        self.deactivate_all_semesters()
        my_query = "INSERT INTO semesters (semester_name, session_id, is_active) VALUES (%s, %s, TRUE)"
        self.mycursor.execute(my_query, (semester_name, session_id))
        self.my_con.commit()


    def get_all_students(self):
        my_query = "SELECT student_id, matric_no, fullname, dept_id, level FROM students"
        self.mycursor.execute(my_query)
        return self.mycursor.fetchall()
    

    def get_all_lecturers(self):
        my_query = "SELECT lecturer_id, staff_id, fullname, dept_id FROM lecturers"
        self.mycursor.execute(my_query)
        return self.mycursor.fetchall()
    
    
    def get_results(self, matric_no):
        my_query = """
            SELECT courses.course_code, courses.course_title, results.test_score, results.exam_score, results.total_score
            FROM results 
            INNER JOIN courses ON results.course_id = courses.course_id
            JOIN students ON results.student_id = students.student_id
            WHERE students.matric_no = %s """
        self.mycursor.execute(my_query, (matric_no,))
        return self.mycursor.fetchall()
    

    def get_assigned_courses(self, lecturer_id):
        my_query = "SELECT course_id, course_code, course_title FROM courses WHERE lecturer_id = %s"
        self.mycursor.execute(my_query, (lecturer_id))
        return self.mycursor.fetchall()
    

    def get_students_in_course(self, course_id):
        my_query = """
            SELECT students.matric_no, students.fullname
            FROM course_registrations
            INNER JOIN students ON course_registrations.student_id = students.student_id
            WHERE course_registrations.course_id = %s """
        self.mycursor.execute(my_query, (course_id))
        return self.mycursor.fetchall()
    

    def get_student_id_by_matric_no(self, matric_no):
        my_query = "SELECT student_id from students WHERE matric_no = %s"
        self.mycursor.execute(my_query, (matric_no))
        return self.mycursor.fetchone()
    

    def check_existing_result(self, student_id, course_id):
        my_query = "SELECT result_id FROM results WHERE student_id = %s AND course_id = %s"
        self.mycursor.execute(my_query, (student_id, course_id))
        return self.mycursor.fetchone()
    

    def update_result(self, test_score, exam_score, total_score, result_id):
        my_query = "UPDATE results SET test_score = %s, exam_score = %s, total_score = %s WHERE result_id = %s "
        self.mycursor.execute(my_query, (test_score, exam_score, total_score, result_id))
        self.my_con.commit()


    def insert_result(self, student_id, course_id, test, exam, total):
        my_query = """
                  INSERT INTO results (student_id, course_id, test_score, exam_score, total)
                  VALUES (%s, %s, %s, %s, %s)"""
        self.mycursor.execute(my_query, (student_id, course_id, test, exam, total))
        self.my_con.commit()


    def insert_question(self, course_id, lecturer_id, question_type,
                        question_text, option_a, option_b, option_c, option_d, correct_option):

        my_query = """
        INSERT INTO questions
        (course_id, lecturer_id, question_type, question_text, option_a, option_b, option_c, option_d, correct_option)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        self.mycursor.execute(my_query, (course_id, lecturer_id, question_type, question_text,
                                  option_a, option_b, option_c, option_d, correct_option))
        self.my_con.commit()


    def get_available_courses(self, level, dept_id):
        my_query = """
            SELECT course_id, course_code, course_title, unit 
            FROM courses 
            WHERE level = %s AND dept_id = %s
        """
        self.mycursor.execute(my_query, (level, dept_id))
        return self.mycursor.fetchall()


    def register_course(self, student_id, course_id, session_id, semester_id):
        check_query = """
            SELECT * FROM course_registrations 
            WHERE student_id = %s AND course_id = %s 
              AND session_id = %s AND semester_id = %s
        """
        self.mycursor.execute(check_query, (student_id, course_id, session_id, semester_id))
        existing = self.mycursor.fetchone()

        if existing:
            return "Course already registered."

    
        insert_query = """
            INSERT INTO course_registrations (student_id, course_id, session_id, semester_id)
            VALUES (%s, %s, %s, %s)
        """
        self.mycursor.execute(insert_query, (student_id, course_id, session_id, semester_id))
        self.my_con.commit()
        return "Course registered successfully."


    def get_registered_courses(self, student_id, session_id, semester_id):
        my_query = """
            SELECT c.course_code, c.course_title, c.unit 
            FROM course_registrations cr
            JOIN courses c ON cr.course_id = c.course_id
            WHERE cr.student_id = %s AND cr.session_id = %s AND cr.semester_id = %s
        """
        self.mycursor.execute(my_query, (student_id, session_id, semester_id))
        return self.mycursor.fetchall()


    def make_payment(self, student_id, session_id, semester_id):
        my_query = """
            INSERT INTO payments (student_id, session_id, semester_id, payment_status)
            VALUES (%s, %s, %s, 'PAID')
        """
        self.mycursor.execute(my_query, (student_id, session_id, semester_id))
        self.my_con.commit()
        return "Payment successful."
    

    def check_payment_status(self, student_id, session_id, semester_id):
        my_query = """
            SELECT payment_status FROM payments 
            WHERE student_id = %s AND session_id = %s AND semester_id = %s
        """
        self.mycursor.execute(my_query, (student_id, session_id, semester_id))
        result = self.mycursor.fetchone()
        return result[0] if result else 'NOT PAID'
    

    def get_questions(self, course_id, question_type):
        my_query = """
            SELECT question_id, question_text, option_a, option_b, option_c, option_d, correct_option
            FROM questions
            WHERE course_id = %s AND question_type = %s
        """
        self.mycursor.execute(my_query, (course_id, question_type))
        return self.mycursor.fetchall()
    

    def get_student_results(self, student_id):
        my_query = """
            SELECT c.course_code, c.course_title, r.test_score, r.exam_score, r.total_score
            FROM results r
            JOIN courses c ON r.course_id = c.course_id
            WHERE r.student_id = %s
        """
        self.mycursor.execute(my_query, (student_id,))
        return self.mycursor.fetchall()
    

    def save_test_result(self, student_id, course_id, session_id, semester_id, test_score):
        my_query = """
            INSERT INTO results (student_id, course_id, session_id, semester_id, test_score)
            VALUES (%s, %s, %s, %s, %s)
        """
        self.mycursor.execute(my_query, (student_id, course_id, session_id, semester_id, test_score))
        self.my_con.commit()


    def save_exam_result(self, student_id, course_id, session_id, semester_id, exam_score):
        my_query = """
            UPDATE results SET exam_score = %s
            WHERE student_id = %s AND course_id = %s AND session_id = %s AND semester_id = %s
        """
        self.mycursor.execute(my_query, (exam_score, student_id, course_id, session_id, semester_id))
        self.my_con.commit()


    def get_student_profile(self, student_id):
        my_query = """
            SELECT student_id, fullname, matric_no, department_id, level, email 
            FROM students 
            WHERE student_id = %s
        """
        self.mycursor.execute(my_query, (student_id,))
        return self.mycursor.fetchone()


    def get_active_session_id(self):
        my_query = "SELECT session_id FROM sessions WHERE is_active = %s"
        val = 1
        self.mycursor.execute(my_query, val)
        result = self.mycursor.fetchone()
        return result[0] if result else None


    def get_active_semester_id(self):
        my_query = "SELECT semester_id FROM semesters WHERE is_active = %s"
        val = 1
        self.mycursor.execute(my_query, val)
        result = self.mycursor.fetchone()
        return result[0] if result else None
         
            





if __name__ == "__main__":
    db = Database()
    db.create_db()
    db.add_db()
    db.create_tables()
    