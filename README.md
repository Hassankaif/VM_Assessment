# Vehicle Management System (Python + MySQL)

A console-based Vehicle Management System built using **Python**, **OOP**, and **MySQL**, following a clean modular architecture similar to real case-study assessments (e.g., Hexaware PGET).

This project demonstrates:

- Python Fundamentals  
- OOP (Classes, Objects, Encapsulation, Modular Architecture)  
- Python–MySQL Integration  
- Custom Exceptions  
- Repository Pattern  
- Database Utility Class  
- CRUD Operations  
- Search & Filter Queries  
- Console-Based User Interface  

---

## 📂 Project Structure

project/
│
├── main.py
├── requirements.txt
│
├── models/
│ └── vehicle.py
│
├── repository/
│ └── vehicleManagement.py
│
├── util_db/
│ └── dbconnection.py
│
├── exceptions/
│ └── vehicle_not_found_exeption.py
│
└── test.py (dummy data insertion test)


---

## 🔧 Features

### ✅ Add Vehicle  
Insert a new vehicle into the database.

### ✅ Delete Vehicle  
Remove a vehicle based on `registrationNo`.

### ✅ Update Vehicle Owner  
Modify the owner of an existing vehicle with validation.

### ✅ Search Vehicle  
Search using brand + model.

### ✅ Filter Vehicles by Owner  
Display vehicles for a specific owner.

### ✅ View All Vehicles  

### ✅ Custom Exception  
`VehicleNotFoundException` raised when updating a non-existing vehicle.

---

## 🗄 Database Schema (MySQL)

```sql
CREATE TABLE IF NOT EXISTS vehicle (
    id INT AUTO_INCREMENT PRIMARY KEY,
    registrationNo VARCHAR(50),
    brand VARCHAR(50),
    model VARCHAR(50),
    owner VARCHAR(50)
);
```

⚙️ Installation & Setup
1. Clone the repository
```
git clone VM_Assessment 
cd project
```
2. Install Python 
```
pip install -r requirements.txt
```
3. Configure MySQL connection

Edit:

util_db/dbconnection.py


Update:
```
host="localhost",
user="root",
password="your_password",
database="appdb"
```
4. Run the Program
python main.py

🧪 Insert Dummy Data for Testing

Run: python test.py

🧰 Technologies Used

Python 3.x

MySQL

mysql-connector-python

OOP (Object-Oriented Programming)

SQL Queries

Console-Based UI

🏗 Architecture Explanation 

vehicle.py ------ Defines the Vehicle model and the SQL table creation logic.

dbconnection.py ------ Handles database connection, cursor creation, commit, and close.

vehicleManagement.py ------ Repository layer containing all CRUD operations and search/filter logic.

vehicle_not_found_exeption.py ------ Custom exception class.

main.py ------ User Interface (menu-driven console app).


📜 License

This project is created for educational, assessment, and practice purposes.