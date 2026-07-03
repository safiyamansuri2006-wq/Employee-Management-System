from employee import (
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee,
    search_by_name,
    total_employees,
    search_by_department,
    export_to_csv,
     employee_statistics
)

from login import login

# ---------------- Login ----------------

if login():

    while True:

        print("\n==============================")
        print(" Employee Management System ")
        print("==============================")

        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Search Employee By Name")
        print("7. Show Total Employees")
        print("8. Search Employees By Department")
        print("9. Export to CSV")
        print("10. Employee Statistics")
        print("11. Exit")

        choice = input("\nEnter Your Choice : ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            search_employee()

        elif choice == "4":
            update_employee()

        elif choice == "5":
            delete_employee()

        elif choice == "6":
            search_by_name()

        elif choice == "7":
            total_employees()

        elif choice == "8":
            search_by_department()

        elif choice == "9":
            export_to_csv()

        elif choice == "10":
            employee_statistics()

        elif choice == "11":
            print("\nThank You!")
            break
        else:
            print("\n❌ Invalid Choice! Please Try Again.")

else:
    print("\n❌ Access Denied!")