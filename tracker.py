##Project - 1 
################CERN/MS Application Tracker####################
#Add Application 
def add_application(applications):
    name = input("Enter Applicant's name: ")
    email = input("Enter Applicant's email: ")
    applications.append((name, email))
    print("Application added successfully!")

def view_applications(applications):
    if not applications:
        print("No applications found.")
    
    else:
        print("List of Applications:")
        
        for i, (name, email) in enumerate(applications, start=1):
            print(f"{i}. Name: {name}, Email: {email}")

def search_application(applications):
    search_name = input("Enter the name of the applicant to search: ")
    found = False
    
    for name, email in applications:
        if name.lower() == search_name.lower():
            print(f"Application found: Name: {name}, Email: {email}")
            found = True
            break
    
    if not found:
        print("Application not found.")

def delete_application(applications):  
    delete_name = input("Enter the name of the applicant to delete: ")
    found = False
    
    for i, (name, email) in enumerate(applications):
        if name.lower() == delete_name.lower():
            del applications[i]
            print(f"Application for {name} deleted successfully.")
            found = True
            break
    
    if not found:
        print("Application not found.")

def main(): 
    print("Welcome to the CERN/MS Application Tracker!")
    applications = []

    while True:
        print("\nOptions:")
        print("1. Add Application")
        print("2. View Applications")
        print("3. Search Application")
        print("4. Delete Application")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_application(applications)

        elif choice == '2':
            view_applications(applications)

        elif choice == '3':
            search_application(applications)

        elif choice == '4':
             delete_application(applications)

        elif choice == '5':
            print("Exiting the application tracker.")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
    