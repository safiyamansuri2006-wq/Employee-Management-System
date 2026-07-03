from db import admin
import getpass

def login():

    attempts = 3

    while attempts > 0:

        username = input("Enter Username : ")

        password = getpass.getpass("Enter Password : ")

        user = admin.find_one({
            "username": username,
            "password": password
        })

        if user:

            print("\n✅ Login Successful!")
            return True

        else:

            attempts -= 1

            print(f"\n❌ Invalid Login! Attempts Left : {attempts}")

    print("\n❌ Too Many Failed Attempts!")

    return False