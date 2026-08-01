# Employee Management System (OOP Wrapper)

## 📌 Project Overview

The **Employee Management System** is a Python console-based application developed using **Object-Oriented Programming (OOP)** concepts. It allows users to create and manage employee records, assign managers and developers, update employee information, and display employee details through a menu-driven interface.

This project demonstrates the implementation of core OOP principles such as **Encapsulation, Inheritance, Method Overloading, Method Overriding, Constructors, Destructors, super(), and issubclass().**

---

## 🎯 Objectives

- Manage employee records.
- Create Manager and Developer employees.
- Store employee information.
- Update employee salary.
- Display employee details.
- Demonstrate Python OOP concepts.

---

## 🛠️ Technologies Used

- Python 3.x
- Object-Oriented Programming (OOP)

---

## 📂 Project Structure

```
Employee-Management-System/
│
├── employee_management.py
├── README.md
```

---

## ✨ Features

- Create Employee
- Create Manager
- Create Developer
- Assign Department to Manager
- Assign Programming Language to Developer
- Update Employee Salary
- Display Individual Employee Details
- Display All Employee Records
- Menu Driven Interface
- Object Destruction Message

---

## 🏗️ OOP Concepts Used

### 1. Class and Object
- Employee
- Manager
- Developer

---

### 2. Inheritance

- Manager inherits Employee
- Developer inherits Employee

```python
class Manager(Employee):
    pass

class Developer(Employee):
    pass
```

---

### 3. Encapsulation

Sensitive attributes like Employee ID and Salary are declared private.

```python
self.__employee_id
self.__employee_salary
```

Getter and Setter methods are used to access these attributes.

---

### 4. Constructor

The constructor initializes employee details.

```python
def __init__(self):
```

---

### 5. Destructor

Destructor displays a message when an object is destroyed.

```python
def __del__(self):
```

---

### 6. Method Overloading

Python does not support true method overloading.

This project simulates constructor overloading using default arguments.

```python
def __init__(self, emp_id=None, name=None, age=None, salary=None):
```

---

### 7. Method Overriding

The `display()` method is overridden in:

- Manager
- Developer

to display additional information.

---

### 8. super()

Used to invoke the constructor and methods of the parent class.

```python
super().__init__()
super().display()
```

---

### 9. issubclass()

Checks whether Manager and Developer are subclasses of Employee.

```python
issubclass(Manager, Employee)
issubclass(Developer, Employee)
```

---

## 📋 Menu

```
========== MENU ==========
1. Add Employee
2. Add Manager
3. Add Developer
4. Display Last Created Object
5. Display All Employees
6. Update Salary
7. Exit
```

---

## 🧾 Employee Details Stored

Each employee record contains:

- Employee ID
- Employee Name
- Employee Age
- Employee Salary

Additional fields:

Manager

- Position
- Department

Developer

- Position
- Programming Language

---

## ▶️ Sample Output

```
========== MENU ==========

1. Add Employee
2. Add Manager
3. Add Developer
4. Display Last Created Object
5. Display All Employees
6. Update Salary
7. Exit

Enter Choice : 2

Enter Employee ID : 101
Enter Employee Name : Rahul
Enter Employee Age : 25
Enter Employee Salary : 50000

Departments

1. HR
2. Finance
3. Sales
4. Operations

Enter Choice : 1

Manager Assigned Successfully.
```

---

## 📚 Learning Outcomes

This project helped in understanding:

- Classes and Objects
- Constructors
- Destructors
- Encapsulation
- Inheritance
- Method Overloading
- Method Overriding
- super()
- issubclass()
- Dictionary Data Storage
- Menu-Driven Programming

---

## 🚀 Future Improvements

- Store employee records in a database.
- Add file handling support.
- Implement employee search by ID.
- Delete employee records.
- Update employee details.
- Add login authentication.
- Create a graphical user interface (GUI).
- Export employee records to CSV or Excel.

---

## 👨‍💻 Author

**Name:** *Mahendra*

**Course:** Python Programming

**Project:** Employee Management System (OOP Wrapper)

---