def display_vault(inventory):
    print("<--Inventory-->")
    for item, quantity in inventory.items():
            print(f"{item}: {quantity}")

def add_item(inventory):
    name = input("Name: ").capitalize()
    try:
        qty = int(input("qty: "))
    except ValueError:
        print("❌ Invalid input! Please enter a whole number for quantity.")
        return inventory    
    if name in inventory:
        inventory[name] += qty
    else:
        inventory[name] = qty
    
    print(f"Updated {name}. New total: {inventory[name]}")
    return inventory

def high_value_item(inventory):
     high_value_item = [item for item, qty in inventory.items() if qty<400]
     print("<---High value--->")
     if high_value_item:
          for item in high_value_item:
               print(f"⭐ {item}")
     else:
          print("no valuable items")
     
def save_vault(inventory):
     with open("vault.txt", "w") as f:
          for item, qty in inventory.items(): 
               f.write(f"{item}:{qty}\n")
    

def main():
      vault = {"Gold": 300, "Silver": 500, "Diamond": 200}

      while True:
        print("\n <---VAULT MENU--->")
        print("1. View vault")
        print("2. add items")
        print("3. High value goods")
        print("4. exit")

        choice = input("Pick an option: ")
        if choice == "1":
            display_vault(vault)

        elif choice == "2":
            vault = add_item(vault)
            save_vault(vault)

        elif choice == "3":
             print("High value goods")
             high_value_item(vault)

        elif choice == "4":
            print("Closing the vault, bye!")
            break
        else:
            print("invalid choice")

main()