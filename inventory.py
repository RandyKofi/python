inventory = {"Aplle": 20, "Avocado": 30, "Mango": 25 }
while True:
    print("="*30)
    print("Inventory Menu")
    print("1. View Inventory")
    print("2. Add item")
    print("3. close menu")
    
    choice = input("pick an option: ")
    if choice == "1":
        for item, quantity in inventory.items():
            print(f"{item}, {quantity}")
    
    if choice == "2":
        name = input("name: ")
        qty = int(input("qty: "))
        if name in inventory:
            inventory[name] += qty
            print(f"{qty} {name} addes to inventory, new total {inventory[name]}")
        else:
            inventory[name] = qty
            print(f"{qty}, {name}, just added, total{inventory[name]}")
    elif choice == "Break":
        print("Goodbye!")
        break
    else:
        print("invalid choice")

