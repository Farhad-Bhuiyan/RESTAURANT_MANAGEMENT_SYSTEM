# Restaurant Management System (Python OOP)

A console-based **Restaurant Management System** developed using Python to practice and demonstrate Object-Oriented Programming (OOP) concepts.

The application simulates basic restaurant operations, allowing administrators to manage food items and employees while customers can explore the menu, add items to their carts, view orders, and pay their bills.

## Features

### Admin Features
- Add new food items to the restaurant menu.
- Remove existing food items.
- View available menu items.
- Add new employees.
- View employee information.

### Customer Features
- View the restaurant menu.
- Search for food items by name.
- Add food items to the shopping cart.
- Specify item quantities.
- View cart details.
- Calculate the total bill.
- Pay the bill and clear the shopping cart.

### General Features
- Separate interfaces for Admin and Customer.
- Automatic total price calculation.
- Basic food availability checking.
- Menu and employee management.

## OOP Concepts Implemented

This project demonstrates several important Object-Oriented Programming concepts:

| OOP Concept | Implementation |
|---|---|
| Classes and Objects | User, Admin, Customer, Employee, Restaurant, Menu, FoodItem, Order |
| Inheritance | Admin, Customer, and Employee inherit from User |
| Abstraction | User inherits from the ABC base class |
| Encapsulation | Data and responsibilities are organized within individual classes |
| Constructors | `__init__()` initializes objects |
| Composition | Restaurant contains a Menu; Customer maintains an Order |
| Instance Methods | Methods handle menu, employee, cart, and billing operations |
| Properties | `total_price` calculates the order total through a property |

## Project Structure

```text
RESTAURANT_MANAGEMENT_SYSTEM/
│
├── main.py
├── user.py
├── restaurant.py
├── menu.py
├── food_item.py
├── order.py
│
└── README.md
```

### File Description

- **main.py:** Main entry point of the application. Handles user interaction and provides separate Admin and Customer menus.
- **user.py:** Defines the User, Admin, Customer, and Employee classes.
- **restaurant.py:** Contains the Restaurant class for managing employees and restaurant information.
- **menu.py:** Handles food menu operations, including adding, finding, displaying, and removing items.
- **food_item.py:** Defines the FoodItem class with food name, price, and quantity.
- **order.py:** Manages customer orders, cart items, total price calculation, and cart clearing.

## Technologies Used

- **Programming Language:** Python
- **Standard Library:** Python ABC module
- **Programming Paradigm:** Object-Oriented Programming (OOP)

No external Python packages are required.

## How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project directory

```bash
cd RESTAURANT_MANAGEMENT_SYSTEM
```

### 3. Run the application

```bash
python main.py
```

## Application Workflow

1. Start the application.
2. Select Admin or Customer.
3. Admin can add food items and manage employees.
4. Customers can view the available menu.
5. Customers can add food items to their shopping carts.
6. The system calculates the total order price.
7. Customers can pay their bills.
8. The shopping cart is cleared after successful payment.

## Learning Objectives

The primary objective of this project is to gain practical experience with Python Object-Oriented Programming.

Through this project, I practiced:

- Creating and organizing classes and objects.
- Implementing inheritance and abstraction.
- Understanding object relationships and composition.
- Separating responsibilities across multiple Python modules.
- Managing collections using lists and dictionaries.
- Implementing basic shopping cart and billing logic.
- Using methods and properties to organize application behavior.

## Future Improvements

Possible improvements for future versions:

- Database integration for persistent storage.
- Admin authentication and authorization.
- Customer order history.
- Payment gateway integration.
- Improved inventory management.
- Automatic stock updates after orders.
- Input validation and exception handling.
- GUI or web-based user interface.

---

**Project Type:** OOP Practice Project  
**Programming Language:** Python  
**Application Type:** Console-Based  
**Status:** Learning Project / Ongoing Development
