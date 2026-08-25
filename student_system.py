from abc import ABC, abstractmethod
# 1. ABSTRACTION: Abstract Base Class
class Person(ABC):
    def __init__(self, name: str, user_id: str):
        self._name = name          # ENCAPSULATION: Protected attributes
        self._user_id = user_id

    @abstractmethod
    def get_role(self) -> str:
        """Abstract method to be implemented by subclasses"""
        pass

    def get_details(self) -> str:
        return f"Name: {self._name} | ID: {self._user_id}"


# 2. INHERITANCE (Level 1): Student Abstract Subclass
class Student(Person, ABC):
    def __init__(self, name: str, user_id: str, academic_year: int):
        super().__init__(name, user_id)
        self.academic_year = academic_year
        self.__grades = {}  # ENCAPSULATION: Private attribute for data privacy

    def add_grade(self, course_name: str, grade: float):
        if 0 <= grade <= 100:
            self.__grades[course_name] = grade
        else:
            print("Error: Grade must be between 0 and 100.")

    def calculate_gpa(self) -> float:
        if not self.__grades:
            return 0.0
        return sum(self.__grades.values()) / len(self.__grades)

    @abstractmethod
    def calculate_fees(self) -> float:
        pass


# 3. MULTI-LEVEL INHERITANCE (Level 2): National Student Subclass
class NationalStudent(Student):
    def __init__(self, name: str, user_id: str, academic_year: int, government_subsidy: float):
        super().__init__(name, user_id, academic_year)
        self.government_subsidy = government_subsidy

    def get_role(self) -> str:
        return "National Student"

    def calculate_fees(self) -> float:
        base_fee = 5000.0
        return max(0.0, base_fee - self.government_subsidy)

    def get_details(self) -> str:
        return f"[{self.get_role()}] {super().get_details()} | Year: {self.academic_year} | GPA: {self.calculate_gpa():.2f} | Fees Due: ${self.calculate_fees():.2f}"


# 3. MULTI-LEVEL INHERITANCE (Level 2): International Student Subclass
class InternationalStudent(Student):
    def __init__(self, name: str, user_id: str, academic_year: int, country_of_origin: str):
        super().__init__(name, user_id, academic_year)
        self.country_of_origin = country_of_origin

    def get_role(self) -> str:
        return "International Student"

    def calculate_fees(self) -> float:
        base_fee = 12000.0
        international_tax = 1500.0
        return base_fee + international_tax

    def get_details(self) -> str:
        return f"[{self.get_role()}] {super().get_details()} | Origin: {self.country_of_origin} | GPA: {self.calculate_gpa():.2f} | Fees Due: ${self.calculate_fees():.2f}"


# Management Class
class SchoolManagementSystem:
    def __init__(self, school_name: str):
        self.school_name = school_name
        self.students = []

    def add_student(self, student: Student):
        self.students.append(student)
        print(f"\n[Success] Added {student._name} to the system.")

    def display_student_roster(self):
        print(f"\n--- Student Records at {self.school_name} ---")
        if not self.students:
            print("No student records found.")
        for s in self.students:
            print(s.get_details())


# --- Execution Block (Interactive Terminal Loop) ---
if __name__ == "__main__":
    sms = SchoolManagementSystem("Future Science University")
    
    print("=== Welcome to School Management System ===")
    
    while True:
        print("\n--- Register a New Student ---")
        name = input("Enter Student Name: ")
        user_id = input("Enter Student ID: ")
        academic_year = int(input("Enter Academic Year (1-4): "))
        
        print("\nSelect Student Type:")
        print("1. National Student")
        print("2. International Student")
        student_type = input("Enter choice (1 or 2): ")
        
        if student_type == "1":
            subsidy = float(input("Enter Government Subsidy Amount ($): "))
            student = NationalStudent(name, user_id, academic_year, subsidy)
        elif student_type == "2":
            country = input("Enter Country of Origin: ")
            student = InternationalStudent(name, user_id, academic_year, country)
        else:
            print("Invalid choice! Defaulting to National Student with $0 subsidy.")
            student = NationalStudent(name, user_id, academic_year, 0.0)

        print("\n--- Enter Grades (Type 'done' when finished) ---")
        while True:
            course = input("Enter Course Name (or 'done'): ")
            if course.lower() == 'done':
                break
            grade = float(input(f"Enter Grade for {course}: "))
            student.add_grade(course, grade)

        sms.add_student(student)
        
        print("\n=================================")
        next_action = input("Do you want to add another student? (yes/no): ")
        if next_action.lower() != 'yes' and next_action.lower() != 'y':
            print("\nExiting registration... Generating final report.")
            break

    sms.display_student_roster()
    print("\nThank you for using the system!")
