print("-------- 5th Python OOP Project- Employee Management System ----------\n\n")

employee_info = {}


class Employee:

    def __init__(self, emp_id=None, name=None, age=None, salary=None):

        # Method Overloading using default arguments
        if emp_id is None:
            self.__employee_id = int(input("Enter Employee ID : "))
            self.__employee_name = input("Enter Employee Name : ")
            self.__employee_age = int(input("Enter Employee Age : "))
            self.__employee_salary = float(input("Enter Employee Salary : "))
        else:
            self.__employee_id = emp_id
            self.__employee_name = name
            self.__employee_age = age
            self.__employee_salary = salary

    # ---------------- Getter Methods ----------------

    def getEmployeeID(self):
        return self.__employee_id

    def getSalary(self):
        return self.__employee_salary

    # ---------------- Setter Methods ----------------

    def setEmployeeID(self, emp_id):
        self.__employee_id = emp_id

    def setSalary(self, salary):
        self.__employee_salary = salary

    # Store Employee

    def store(self):

        employee_info[self.__employee_id] = {
            "id": self.__employee_id,
            "name": self.__employee_name,
            "age": self.__employee_age,
            "salary": self.__employee_salary
        }

        print("\nEmployee Added Successfully.\n")

    # Display

    def display(self):

        print("----------------------------")
        print("Employee ID :", self.__employee_id)
        print("Name        :", self.__employee_name)
        print("Age         :", self.__employee_age)
        print("Salary      :", self.__employee_salary)

    def __del__(self):
        print("Object Destroyed Successfully")


# Manager

class Manager(Employee):

    def __init__(self):
        super().__init__()

    def selectDepartment(self):

        emp_id = self.getEmployeeID()

        print("\nDepartments")
        print("1. HR")
        print("2. Finance")
        print("3. Sales")
        print("4. Operations")

        choice = int(input("Enter Choice : "))

        if choice == 1:
            dept = "HR"

        elif choice == 2:
            dept = "Finance"

        elif choice == 3:
            dept = "Sales"

        elif choice == 4:
            dept = "Operations"

        else:
            print("Invalid Choice")
            return

        employee_info[emp_id]["position"] = "Manager"
        employee_info[emp_id]["department"] = dept

        print("Manager Assigned Successfully.")

    # Method Overriding

    def display(self):

        super().display()

        emp = employee_info[self.getEmployeeID()]

        print("Position    :", emp.get("position", "-"))
        print("Department  :", emp.get("department", "-"))


#  Developer 
class Developer(Employee):

    def __init__(self):
        super().__init__()

    def selectLanguage(self):

        emp_id = self.getEmployeeID()

        print("\nProgramming Languages")
        print("1. Python")
        print("2. Java")
        print("3. C++")
        print("4. JavaScript")

        choice = int(input("Enter Choice : "))

        if choice == 1:
            language = "Python"

        elif choice == 2:
            language = "Java"

        elif choice == 3:
            language = "C++"

        elif choice == 4:
            language = "JavaScript"

        else:
            print("Invalid Choice")
            return

        employee_info[emp_id]["position"] = "Developer"
        employee_info[emp_id]["language"] = language

        print("Developer Assigned Successfully.")

    # Method Overriding

    def display(self):

        super().display()

        emp = employee_info[self.getEmployeeID()]

        print("Position    :", emp.get("position", "-"))
        print("Language    :", emp.get("language", "-"))


# Main Program 

print("Manager is subclass of Employee :", issubclass(Manager, Employee))
print("Developer is subclass of Employee :", issubclass(Developer, Employee))

last_obj = None

while True:

    print("\n========== MENU ==========")
    print("1. Add Employee")
    print("2. Add Manager")
    print("3. Add Developer")
    print("4. Display Last Created Object")
    print("5. Display All Employees")
    print("6. Update Salary")
    print("7. Exit")

    choice = int(input("Enter Choice : "))

    match choice:

        case 1:

            obj = Employee()

            obj.store()

            last_obj = obj

        case 2:

            obj = Manager()

            obj.store()

            obj.selectDepartment()

            last_obj = obj

        case 3:

            obj = Developer()

            obj.store()

            obj.selectLanguage()

            last_obj = obj

        case 4:

            if last_obj:
                last_obj.display()
            else:
                print("No Object Created Yet.")

        case 5:

            if len(employee_info) == 0:
                print("No Employee Records Found")

            else:

                print("\n========== Employee Records ==========")

                for emp in employee_info.values():

                    print("--------------------------------")
                    print("ID :", emp["id"])
                    print("Name :", emp["name"])
                    print("Age :", emp["age"])
                    print("Salary :", emp["salary"])

                    if "position" in emp:
                        print("Position :", emp["position"])

                    if "department" in emp:
                        print("Department :", emp["department"])

                    if "language" in emp:
                        print("Language :", emp["language"])

        case 6:

            emp_id = int(input("Enter Employee ID : "))

            if emp_id in employee_info:

                salary = float(input("Enter New Salary : "))

                employee_info[emp_id]["salary"] = salary

                print("Salary Updated Successfully.")

            else:

                print("Employee Not Found.")

        case 7:

            print("Thank You")
            break

        case _:

            print("Invalid Choice.")