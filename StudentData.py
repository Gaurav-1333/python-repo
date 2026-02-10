class student :
def__init__(self, student_id, name, marks):
self.student_id = student_id
self.name = name
self.marks = marks

def__repr__(self):
return f"ID: {self.student_id}, Name: {self.name}, Marks: {self.marks}"

def is_valid_student(student_id, name, marks):
    
    if student_id <= 0 or not name.isalpha() or len(name) == 0 or marks < 0 or marks > 100:
        
        if student_id <= 0:
            print("Student ID must be greater than 0.")
        elif not name.isalpha() or len(name) == 0:
            print("Name must contain only alphabets and can't be empty.")
        elif marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
        return False
    return True

    def main():
        students = []
    n = int(input("How many students do you want to enter? "))
    count = 0 

    while count < n:
        student_id = int(input("Enter student ID: "))
        name = input("Enter student name: ")
        marks = int(input("Enter student marks: "))

        

        

    



    



