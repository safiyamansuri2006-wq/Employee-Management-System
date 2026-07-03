from db import employees
import csv
# ---------------- Add Employee ----------------

def add_employee():

    try:

        emp_id = int(input("Enter Employee ID : "))

        existing_employee = employees.find_one({"emp_id": emp_id})

        if existing_employee:
            print("\n❌ Employee ID Already Exists!")
            return

        name = input("Enter Employee Name : ")
        department = input("Enter Department : ")
        salary = float(input("Enter Salary : "))

        employee = {
            "emp_id": emp_id,
            "name": name,
            "department": department,
            "salary": salary
        }

        employees.insert_one(employee)

        print("\n✅ Employee Added Successfully!")

    except ValueError:

        print("\n❌ Invalid Input! Please Enter Numbers Correctly.")

# ---------------- View Employees ----------------
def view_employees():

    try:

        all_employees = employees.find()

        print(f"{'ID':<10}{'Name':<20}{'Department':<20}{'Salary'}")
        print("-" * 60)

        for employee in all_employees:

            print(
                f"{employee['emp_id']:<10}"
                f"{employee['name']:<20}"
                f"{employee['department']:<20}"
                f"{employee['salary']}"
            )

    except Exception as e:
        print("Error :", e)

# ---------------- Search Employee ----------------
def search_employee():

    try:

        emp_id = int(input("Enter Employee ID to Search : "))

        employee = employees.find_one({"emp_id": emp_id})

        if employee:

            print("\n========== Employee Found ==========")
            print("Employee ID :", employee["emp_id"])
            print("Name        :", employee["name"])
            print("Department  :", employee["department"])
            print("Salary      :", employee["salary"])

        else:
            print("\n❌ Employee Not Found!")

    except ValueError:
        print("\n❌ Employee ID must be a number.")

    except Exception as e:
        print("\n❌ Error :", e)

# ---------------- Update  Employee ----------------
def update_employee():

    try:

        emp_id = int(input("Enter Employee ID to Update : "))

        employee = employees.find_one({"emp_id": emp_id})

        if employee:

            print("\nCurrent Details")
            print("--------------------------")
            print("Name       :", employee["name"])
            print("Department :", employee["department"])
            print("Salary     :", employee["salary"])

            new_department = input("\nEnter New Department : ")
            new_salary = float(input("Enter New Salary : "))

            employees.update_one(
                {"emp_id": emp_id},
                {
                    "$set": {
                        "department": new_department,
                        "salary": new_salary
                    }
                }
            )

            print("\n✅ Employee Updated Successfully!")

        else:
            print("\n❌ Employee Not Found!")

    except ValueError:
        print("\n❌ Invalid Input! Please Enter Correct Values.")

    except Exception as e:
        print("\n❌ Error :", e)
# ---------------- Delete   Employee ----------------
def delete_employee():

    try:

        emp_id = int(input("Enter Employee ID to Delete : "))

        employee = employees.find_one({"emp_id": emp_id})

        if employee:

            print("\nEmployee Details")
            print("------------------------")
            print("ID         :", employee["emp_id"])
            print("Name       :", employee["name"])
            print("Department :", employee["department"])
            print("Salary     :", employee["salary"])

            confirm = input("\nAre you sure you want to delete? (Y/N) : ")

            if confirm.upper() == "Y":

                employees.delete_one({"emp_id": emp_id})

                print("\n✅ Employee Deleted Successfully!")

            else:

                print("\n❌ Delete Cancelled!")

        else:

            print("\n❌ Employee Not Found!")

    except ValueError:

        print("\n❌ Employee ID must be a number.")

    except Exception as e:

        print("\n❌ Error :", e)
# ---------------- Search employee By Name ----------------
def search_by_name():

    try:

        name = input("Enter Employee Name : ")

        employees_list = employees.find({"name": name})

        found = False

        print("\n========== Search Result ==========")

        for employee in employees_list:
            found = True
            print("------------------------------")
            print("Employee ID :", employee["emp_id"])
            print("Name        :", employee["name"])
            print("Department  :", employee["department"])
            print("Salary      :", employee["salary"])

        if not found:
            print("\n❌ Employee Not Found!")

    except Exception as e:
        print("\n❌ Error :", e)

# ---------------- Total Employee ----------------        
def total_employees():

    try:

        total = employees.count_documents({})

        print("\n==============================")
        print("Total Employees :", total)
        print("==============================")

    except Exception as e:
        print("\n❌ Error :", e)  

# ---------------- Serach by Department----------------     
def search_by_department():

    try:

        department = input("Enter Department : ")

        result = employees.find({"department": department})

        found = False

        print("\n========== Employees ==========")

        for employee in result:

            found = True

            print("------------------------")
            print("ID :", employee["emp_id"])
            print("Name :", employee["name"])
            print("Salary :", employee["salary"])

        if not found:
            print("\nNo Employee Found!")

    except Exception as e:
        print("\n❌ Error :", e)  

       

def export_to_csv():
    try:

        file = open("employees.csv", "w", newline="")

        writer = csv.writer(file)

        writer.writerow(["ID", "Name", "Department", "Salary"])

        all_employees = employees.find()

        for employee in all_employees:

            writer.writerow([
                employee["emp_id"],
                employee["name"],
                employee["department"],
                employee["salary"]
            ])

        file.close()

        print("\n✅ Data Exported Successfully!")

    except Exception as e:

        print("Error :", e)  
        
def employee_statistics():
    try:

        total = employees.count_documents({})

        if total == 0:
            print("\n❌ No Employees Found!")
            return

        highest = employees.find_one(sort=[("salary", -1)])

        lowest = employees.find_one(sort=[("salary", 1)])

        total_salary = 0

        all_employees = employees.find()

        for employee in all_employees:

            total_salary += employee["salary"]

        average_salary = total_salary / total

        print("\n==============================")
        print(" Employee Statistics ")
        print("==============================")
        print("Total Employees :", total)
        print("Highest Salary  :", highest["salary"])
        print("Lowest Salary   :", lowest["salary"])
        print("Average Salary  :", round(average_salary, 2))

    except Exception as e:

        print("\n❌ Error :", e)
        