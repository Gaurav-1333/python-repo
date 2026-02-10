class Employee:
    def __init__(self, emp_id, name, email):
        self.emp_id = emp_id
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.emp_id},{self.name},{self.email}"


n = int(input("Enter number of employees: "))
i = 0
with open("employee_data.csv","a+") as employee , open("marsh_data.csv","a") as marsh,open("mmc_data.csv","a") as mmc:
    while i<n:
        id = int(input("Enter the ID : "))
        name = input("Enter the Name : ")
        email = input("Enter the Email : ")

        if(id > 0 and name != " " and email.endswith("@marsh.com") or email.endswith("@mmc.com")):
            e1 = Employee(id,name,email)
            i += 1
            employee.write(e1)
        else:
            print("Invalid Data Entered!!!")
#     with open("employee_data.csv", "a", newline="") as employee_file, \
#          open("marsh_data.csv", "a", newline="") as marsh_file, \
#          open("mmc_data.csv", "a", newline="") as mmc_file:
        
#         employee_writer = csv.writer(employee_file)
#         marsh_writer = csv.writer(marsh_file)
#         mmc_writer = csv.writer(mmc_file)

#         if employee_file.tell() == 0:
#             employee_writer.writerow(['Employee ID', 'Employee Name', 'Employee Email'])
#         if marsh_file.tell() == 0:
#             marsh_writer.writerow(['Employee ID', 'Employee Name', 'Employee Email'])
#         if mmc_file.tell() == 0:
#             mmc_writer.writerow(['Employee ID', 'Employee Name', 'Employee Email'])

#         for emp in employees:
            
#             employee_writer.writerow([emp.emp_id, emp.name, emp.email])

#             if emp.email.endswith('@marsh.com'):
#                 marsh_writer.writerow([emp.emp_id, emp.name, emp.email])

#             elif emp.email.endswith('@mmc.com'):
#                 mmc_writer.writerow([emp.emp_id, emp.name, emp.email])

#     print("Data written successfully to CSV files.")

# if __name__ == "__main__":
#     main()
