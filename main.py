from food_item import FoodItem
from menu import Menu
from order import Order
from restaurant import Restaurant
from user import Employee,Admin,Customer


mama_restaurant = Restaurant("It's Mama Restaurant")

def customer_menu():
    name = input("Enter Your Name: ")
    email = input("Enter Your Email: ")
    phone = input("Enter Your Phone: ")
    address = input("Enter Your Address: ")
    customer = Customer(name=name,email=email,phone=phone,address=address)
    
    while True:
        print(f"Welcome {customer.name}")
        print("1. View Menu")
        print("2. Add Item to Cart")
        print("3. View Cart")
        print("4. PayBill")
        print("5. Exit")
        
        choice = int(input("Enter Your Choice: "))
        if choice == 1:
            customer.view_menu(mama_restaurant)
        elif choice == 2:
            item_name = input("Enter Item Name: ")
            item_quantity = int(input("Enter Item Quantity: "))
            customer.add_to_cart(restaurant=mama_restaurant,item_name=item_name,quantity=item_quantity)
        elif choice == 3:
            customer.view_cart()
        elif choice == 4:
            customer.pay_bill()
        elif choice == 5:
            break
        else:
            print("Invalid Input")

def admin_menu():
    name = input("Enter Your Name: ")
    email = input("Enter Your Email: ")
    phone = input("Enter Your Phone: ")
    address = input("Enter Your Address: ")
    admin = Admin(name=name,email=email,phone=phone,address=address)
    
    while True:
        print(f"Welcome {admin.name}")
        print("1. Add New Item")
        print("2. Add New Employee")
        print("3. View Employee")
        print("4. View Item")
        print("5. Delete Item")
        print("6. Exit")
        
        choice = int(input("Enter Your Choice: "))
        if choice == 1:
            item_name = input("Enter Item Name: ")
            item_price = input("Enter Item Price: ")
            item_quantity = input("Enter Item Quantity: ")
            item = FoodItem(name=item_name,price=item_price,quantity=item_quantity)
            admin.add_menu_item(restaurant=mama_restaurant,item=item)
        elif choice == 2:
            name = input("Enter Your Name: ")
            email = input("Enter Your Email: ")
            phone = input("Enter Your Phone: ")
            address = input("Enter Your Address: ")
            designation = input("Enter Employee Designation: ")
            age = input("Enter Employee Age: ")
            salary = input("Enter Employee Salary: ")
            employee = Employee(name=name,phone=phone,email=email,address=address,designation=designation,age=age,salary=salary)
            admin.add_employee(restaurant=mama_restaurant,employee=employee)
        elif choice == 3:
            admin.view_employee(restaurant=mama_restaurant)
        elif choice == 4:
            admin.show_menu(restaurant=mama_restaurant)
        elif choice == 5:
            item_name = input("Enter Item Name: ")
            admin.remove_item(restaurant=mama_restaurant,item=item_name)
        elif choice == 6:
            break
        else:
            print("Invalid Input")


while True:
    print("Welcome!!!")
    print("1. Customer")
    print("2. Admin")
    print("3. Exit")
    
    choice = int(input("Enter Your Choice: "))
    
    if choice == 1:
        customer_menu()
    elif choice == 2:
        admin_menu()
    elif choice == 3:
        break
    else:
        print("Invalid Choice")