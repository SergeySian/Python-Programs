# ==========================================
# DRUG DISTRIBUTION STOCK MANAGEMENT SYSTEM
# ==========================================

# List to store drug records
drug_inventory = []

# Lambda function to calculate total value
calculate_value = lambda price, qty: price * qty


# Function to add new drug
def add_drug():
    drug_id = len(drug_inventory) + 1
    name = input("Enter Drug Name: ")
    company = input("Enter Company Name: ")
    price = float(input("Enter Price per Unit: "))
    quantity = int(input("Enter Quantity: "))

    # TODO 1:
    # Create a dictionary named 'drug' with keys:
    # id, name, company, price, quantity
    
    # TODO 2:
    # Append the dictionary into drug_inventory list
    
    print("Drug added successfully!\n")


# Function to view all drugs
def view_drugs():
    if not drug_inventory:
        print("No drugs available.\n")
        return

    print("\n--- Drug Inventory ---")
    
    # TODO 3:
    # Use a loop to display all drugs
    # Also calculate total value using lambda
    # Display in proper format


# Function to search drug by name
def search_drug():
    search_name = input("Enter drug name to search: ").lower()

    found = False
    for drug in drug_inventory:
        if drug["name"].lower() == search_name:
            print("✅ Drug Found:")
            print(drug)
            found = True

    if not found:
        print("❌ Drug not found.\n")
   


# Function to update stock
def update_stock():
    drug_id = int(input("Enter Drug ID to update: "))

    # TODO 5:
    # Find drug by ID
    # Ask quantity to add
    # Increase stock
    # If ID not found, show message


# Function to distribute drug
def distribute_drug():
    drug_id = int(input("Enter Drug ID to distribute: "))

    # TODO 6:
    # Find drug by ID
    # Ask quantity to distribute
    # Check if stock is sufficient
    # Deduct quantity
    # Calculate total price using lambda
    # Display total price


# Function to calculate total inventory value
def total_inventory_value():
    
    # TODO 7:
    # Calculate total inventory value
    # Use lambda function
    # Print final value


# ================= MENU ===================
def menu():
    while True:
        print("""
======= DRUG STOCK SYSTEM =======
1. Add Drug
2. View All Drugs
3. Search Drug
4. Update Stock
5. Distribute Drug
6. Total Inventory Value
7. Exit
=================================
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_drug()
        elif choice == "2":
            view_drugs()
        elif choice == "3":
            search_drug()
        elif choice == "4":
            update_stock()
        elif choice == "5":
            distribute_drug()
        elif choice == "6":
            total_inventory_value()
        elif choice == "7":
            print("Exiting system...")
            break
        else:
            print("Invalid choice!\n")


# Run program
menu()
