def add_item(menu, item):
    menu.append(item)
def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} not found in menu!")
def check_item(menu, item):
    return f"{item} is available" if item in menu else f"{item} is not available"

menu = input("Enter  menu items: ").split(",")
menu = [m.strip() for m in menu]
add_item(menu, input("Enter item to add: "))
remove_item(menu, input("Enter item to remove: "))
print("Updated menu:", menu)
check_item_name = input("Enter item to check availability: ")
print(check_item(menu, check_item_name))
