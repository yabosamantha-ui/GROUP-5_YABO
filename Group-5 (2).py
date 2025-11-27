# ======== LOAD DATA ========
items = [
    {"id": 1, "name": "Coke", "price": 25, "stock": 20},
    {"id": 2, "name": "Sprite", "price": 25, "stock": 30},
]


# ======== INTEGER INPUT FUNCTION ========
def input_int(prompt):
    while True:
        value = input(prompt)
        if value.isdigit():     # checks if numbers only
            return int(value)
        else:
            print("Invalid input! Numbers only. Try again.")


# ======== DISPLAY MENU ========
def display_menu():
    print("\n========== POINT OF SALE SYSTEM ==========")
    print("1. Add Item")
    print("2. View Items")
    print("3. Search Item")
    print("4. Delete Item")
    print("5. Save Data")
    print("6. Exit")
    print("==========================================")


# ======== ADD ITEM ========
def add_item():
    print("\n--- ADD ITEM ---")
    item_id = input_int("Enter Item ID (numbers only): ")
    name = input("Enter Item Name: ")

    price = input_int("Enter Item Price (numbers only): ")
    stock = input_int("Enter Item Stock (numbers only): ")

    items.append({"id": item_id, "name": name, "price": price, "stock": stock})

    print("\n--- RESULT ---")
    print(f"Item '{name}' added successfully!")


# ======== VIEW ITEMS ========
def view_items():
    print("\n--- VIEW ITEMS ---")
    if not items:
        print("No items available.")
    else:
        for item in items:
            print(f"ID: {item['id']} | Name: {item['name']} | Price: {item['price']} | Stock: {item['stock']}")

    print("\n--- RESULT ---")
    print("Items displayed successfully.")


# ======== SEARCH ITEM ========
def search_item():
    print("\n--- SEARCH ITEM ---")
    term = input("Enter item name to search: ").lower()

    print("\nProcessing search...")

    found = False
    for item in items:
        if term in item["name"].lower():
            print(f"Found: {item['name']} | Price: {item['price']} | Stock: {item['stock']}")
            found = True

    print("\n--- RESULT ---")
    if not found:
        print("No matching item found.")
    else:
        print("Search done.")


# ======== DELETE ITEM ========
def delete_item():
    print("\n--- DELETE ITEM ---")
    item_id = input_int("Enter Item ID to delete (numbers only): ")

    for item in items:
        if item["id"] == item_id:
            items.remove(item)
            print("\n--- RESULT ---")
            print("Item deleted successfully!")
            return

    print("\n--- RESULT ---")
    print("Item not found.")


# ======== SAVE DATA ========
def save_data():
    print("\n--- SAVE DATA ---")
    print("Data saved successfully! (simulation only)")
    print("\n--- RESULT ---")
    print("Save complete.")


# ======== MAIN LOOP ========
def main():
    print("Loading data...")
    while True:
        display_menu()
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_item()
        elif choice == "2":
            view_items()
        elif choice == "3":
            search_item()
        elif choice == "4":
            delete_item()
        elif choice == "5":
            save_data()
        elif choice == "6":
            print("\nProgram End.")
            break
        else:
            print("Invalid option. Try again.")


# ======== START PROGRAM ========
main()
