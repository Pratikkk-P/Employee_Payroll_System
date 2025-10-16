class Employee:
    def __init__(self, name, emp_id, basic_salary):
        self.name = name
        self.emp_id = emp_id
        self.basic_salary = basic_salary

    def calculate_allowances(self):
        # For simplicity: HRA 10%, DA 5% of basic salary
        self.hra = 0.10 * self.basic_salary
        self.da = 0.05 * self.basic_salary

    def calculate_deductions(self):
        # For simplicity: Tax 8% of basic salary
        self.tax = 0.08 * self.basic_salary

    def calculate_net_salary(self):
        self.calculate_allowances()
        self.calculate_deductions()
        self.net_salary = self.basic_salary + self.hra + self.da - self.tax
        return self.net_salary

    def display_salary_slip(self):
        print(f"\nSalary Slip for {self.name} (ID: {self.emp_id})")
        print(f"Basic Salary: ₹{self.basic_salary:.2f}")
        print(f"HRA: ₹{self.hra:.2f}")
        print(f"DA: ₹{self.da:.2f}")
        print(f"Tax: ₹{self.tax:.2f}")
        print(f"Net Salary: ₹{self.net_salary:.2f}")


# Example usage
def main():
    employees = []

    while True:
        print("\n1. Add Employee\n2. Show Salary Slip\n3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            emp_id = input("Enter Employee ID: ")
            salary = float(input("Enter Basic Salary: "))
            emp = Employee(name, emp_id, salary)
            employees.append(emp)
            print(f"Employee {name} added successfully!")

        elif choice == "2":
            if not employees:
                print("No employees found!")
                continue
            for emp in employees:
                emp.calculate_net_salary()
                emp.display_salary_slip()

        elif choice == "3":
            print("Exiting Payroll System.")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
