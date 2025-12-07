from repository.vehicleManagement import VehicleManager
from models.vehicle import Vehicle


def main():
    ourManager=VehicleManager()
    while True:
        print()
        print("---Vehicle Management System---")
        print("1. Add vehicle")
        print("2. Delete vehicle")
        print("3. Update vehicle owner")
        print("4. Search vehicle")
        print("5. Get all vehicles")
        print("6. Filter vehicles by owner")
        print("7. Exit")
        print()
        choice = input("Enter your choice: ")
        if choice == "1":
            registrationNumber = input("Enter registration number: ")
            brand = input("Enter brand: ")
            model = input("Enter model: ")
            owner = input("Enter owner: ")
            new_vehicle=Vehicle(registrationNumber,brand,model,owner)
            ourManager.add_vehicle(registrationNumber,brand,model,owner)
            print("OUTPUT:\nVehicle added successfully")
            
        elif choice == "2":
            registrationNumber = input("Enter registration number: ")
            ourManager.delete_vehicle(registrationNumber)
            print("OUTPUT:\nVehicle deleted successfully")
            
        elif choice == "3":
            registrationNumber = input("Enter registration number: ")
            owner = input("Enter owner: ")
            ourManager.update_vehicle_owner(registrationNumber,owner)
            print("OUTPUT:\nVehicle owner updated successfully")
            
        elif choice == "4":
            brand = input("Enter brand: ")
            model = input("Enter model: ")
            rows=ourManager.search_vehicle(brand,model)
            print("OUTPUT:\n")
            for r in rows:
                print(f"id: {r[0]}, registrationNumber: {r[1]}, brand: {r[2]}, model: {r[3]}, owner: {r[4]}")
        elif choice == "5":
            rows=ourManager.get_all_vehicles()
            print("OUTPUT:\n")
            for r in rows:
                print(f"id: {r[0]}, registrationNumber: {r[1]}, brand: {r[2]}, model: {r[3]}, owner: {r[4]}")
        elif choice == "6":
            owner = input("Enter owner: ")
            rows=ourManager.filter_vehicles_by_owner(owner)
            print("OUTPUT:\n")
            for r in rows:
                print(f"id: {r[0]}, registrationNumber: {r[1]}, brand: {r[2]}, model: {r[3]}, owner: {r[4]}")
        elif choice == "7":
            ourManager.db.close()
            print("OUTPUT:\n")
            print("Connection closed. Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__=="__main__":
    main()
    