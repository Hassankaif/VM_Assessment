# from util_db.dbconnection import DBConnection

# db = DBConnection()
# cursor = db.get_cursor()

# cursor.execute("""
# INSERT INTO vehicle (registrationNo, brand, model, owner)
# VALUES 
# ('TN10AB1234', 'Toyota', 'Innova', 'Hassan'),
# ('TN22XY9211', 'Honda', 'City', 'Rahul'),
# ('TN02MN8765', 'Hyundai', 'Creta', 'Amit');
# """)

# db.commit()
# db.close()

# print("Dummy data inserted successfully!")

from repository.vehicleManagement import VehicleManager

vm = VehicleManager()

vm.add_vehicle("TN10AB1234", "Toyota", "Innova", "Hassan")
vm.add_vehicle("TN22XY9211", "Honda", "City", "Rahul")
vm.add_vehicle("TN02MN8765", "Hyundai", "Creta", "Amit")

print("Dummy data inserted!")
