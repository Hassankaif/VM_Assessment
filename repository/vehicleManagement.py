from util_db.dbconnection import DBConnection
from exceptions.vehicle_not_found_exeption import VehicleNotFoundException
from models.vehicle import Vehicle

class VehicleManager:
    
    def __init__(self):
        self.db= DBConnection() 
        self.cursor=self.db.get_cursor()
        Vehicle.create_table(self.cursor)
        self.db.commit()
        
    def add_vehicle(self,registrationNumber,brand,model,owner):
        query="insert into vehicle(registrationNumber,brand,model,owner) values(%s,%s,%s,%s)"
        try:
            self.cursor.execute(query,(registrationNumber,brand,model,owner))
            self.db.commit()
            return True
        except Exception as e:
            print(e)
    
    def delete_vehicle(self,registrationNumber):
        check_query="select * from vehicle where registrationNumber=%s"
        query="delete from vehicle where registrationNumber=%s"
        try:
            self.cursor.execute(check_query,(registrationNumber,))
            user_exits=self.cursor.fetchone()
            if user_exits is None:
                raise VehicleNotFoundException
            self.cursor.execute(query,(registrationNumber,))
            self.db.commit()
            return True
        except Exception as e:
            print(e)
    
    def update_vehicle_owner(self,registrationNumber,owner):
        check_query="select * from vehicle where registrationNumber=%s"
        real_query="update vehicle set owner=%s where registrationNumber=%s"
        try:
            self.cursor.execute(check_query,(registrationNumber,))
            user_exits=self.cursor.fetchone()
            if user_exits is None:
                raise VehicleNotFoundException
            self.cursor.execute(real_query,(owner,registrationNumber))
            self.db.commit()
            return True
        except Exception as e:
            print(e)
            
    def search_vehicle(self,brand,model):
        query="select * from vehicle where brand=%s or model=%s"
        try:
            self.cursor.execute(query,(brand,model))
            return self.cursor.fetchall()
        except Exception as e:
            print(e)
            
    def get_all_vehicles(self):
        query="select * from vehicle"
        try:
            self.cursor.execute(query)
            return self.cursor.fetchall()
        except Exception as e:
            print(e)
            
    def filter_vehicles_by_owner(self,owner):
        query="select * from vehicle where owner=%s"
        try:
            self.cursor.execute(query,(owner,))
            return self.cursor.fetchall()
        except Exception as e:
            print(e)
            
            
    