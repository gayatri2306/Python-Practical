

class Employee:

    def __init__(self, name, department, base_salary):

        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):

        return self.base_salary


# Full Time Employee

class FullTimeEmployee(Employee):

    def __init__(self, name, department, base_salary,
                 hra, da, bonus):

        super().__init__(name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):

        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee

class PartTimeEmployee(Employee):

    def __init__(self, name, department, hourly_rate, hours):

        super().__init__(name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):

        return self.hourly_rate * self.hours


# Intern

class Intern(Employee):

    def __init__(self, name, department, stipend, attendance):

        super().__init__(name, department, 0)

        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):

        return self.stipend * (self.attendance / 100)


# Main Program

employees = []

while True:

    print("\n===== UNIVERSITY PAYROLL SYSTEM =====")

    print("1. Full Time Employee")
    print("2. Part Time Employee")
    print("3. Intern")
    print("4. Generate Payroll Report")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        name = input("Enter name: ")
        dept = input("Enter department: ")

        salary = float(input("Enter base salary: "))
        hra = float(input("Enter HRA: "))
        da = float(input("Enter DA: "))
        bonus = float(input("Enter Bonus: "))

        emp = FullTimeEmployee(
            name, dept, salary, hra, da, bonus
        )

        employees.append(emp)

        print("Full Time Employee Added")

    elif choice == 2:

        name = input("Enter name: ")
        dept = input("Enter department: ")

        rate = float(input("Enter hourly rate: "))
        hours = float(input("Enter working hours: "))

        emp = PartTimeEmployee(
            name, dept, rate, hours
        )

        employees.append(emp)

        print("Part Time Employee Added")

    elif choice == 3:

        name = input("Enter name: ")
        dept = input("Enter department: ")

        stipend = float(input("Enter fixed stipend: "))
        attendance = float(input("Enter attendance percentage: "))

        emp = Intern(
            name, dept, stipend, attendance
        )

        employees.append(emp)

        print("Intern Added")

    elif choice == 4:

        total = 0

        print("\n===== MONTHLY PAYROLL REPORT =====")

        for emp in employees:

            salary = emp.calculate_salary()

            print("\nName:", emp.name)
            print("Department:", emp.department)
            print("Monthly Salary:", salary)

            total += salary

        print("\nTotal Payroll Expenditure:", total)

    elif choice == 5:

        print("Payroll System Closed")
        break

    else:
        print("Invalid Choice")
