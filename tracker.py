##Project - 1 
################CERN/MS Application Tracker####################
#Add Application 
def add_application(applications):
    name = input("Enter Applicant's name: ")
    email = input("Enter Applicant's email: ")
    status = input("Enter Application Status: ")
    applications.append((name, email, status))
    print("Application added successfully!")

def view_applications(applications):
    if not applications:
        print("No applications found.")
    
    else:
        print("List of Applications:")
        
        for i, (name, email, status) in enumerate(applications, start=1):
            print(f"{i}. Name: {name}, Email: {email}, Status: {status}")

def search_application(applications):
    search_name = input("Enter the name of the applicant to search: ")
    found = False
    
    for name, email, status in applications:
        if name.lower() == search_name.lower():
            print(f"Application found: Name: {name}, Email: {email}, Status: {status}")
            found = True
            break
    
    if not found:
        print("Application not found.")

def delete_application(applications):  
    delete_name = input("Enter the name of the applicant to delete: ")
    found = False
    
    for i, (name, email, status) in enumerate(applications):
        if name.lower() == delete_name.lower():
            del applications[i]
            print(f"Application for {name} deleted successfully.")
            found = True
            break
    
    if not found:
        print("Application not found.")

def show_statistics(applications):
    total = len(applications)

    applied = 0
    interview = 0
    rejected = 0
    accepted = 0

    for name, email, status in applications:

        if status.lower() == "applied":
            applied += 1

        elif status.lower() == "interview":
            interview += 1

        elif status.lower() == "rejected":
            rejected += 1

        elif status.lower() == "accepted":
            accepted += 1

    print("\n===== Statistics =====")
    print(f"Total Applications: {total}")
    print(f"Applied: {applied}")
    print(f"Interview: {interview}")
    print(f"Rejected: {rejected}")
    print(f"Accepted: {accepted}")

def main(): 
    print("Welcome to the CERN/MS Application Tracker!")
    applications = []

    while True:
        print("\nOptions:")
        print("1. Add Application")
        print("2. View Applications")
        print("3. Search Application")
        print("4. Delete Application")
        print("5. Statistics")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_application(applications)

        elif choice == '2':
            view_applications(applications)

        elif choice == '3':
            search_application(applications)

        elif choice == '4':
             delete_application(applications)

        elif choice == '5':
            show_statistics(applications)

        elif choice == '6':
            print("Exiting the application tracker.")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
    