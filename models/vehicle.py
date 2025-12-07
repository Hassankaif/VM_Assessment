class Vehicle:
    
    def __init__(self, registraionNumber,brand,model,owner,):
        self.registraionNumber = registraionNumber
        self.brand = brand
        self.model = model
        self.owner = owner
        
    def __str__(self):
        return f"{self.registraionNumber} {self.brand} {self.model} {self.owner}"
    
    @staticmethod
    def create_table(cursor):
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicle (
            id INT AUTO_INCREMENT PRIMARY KEY,
            registrationNumber VARCHAR(20) UNIQUE,
            brand VARCHAR(20),
            model VARCHAR(20),
            owner VARCHAR(20)
        )
        """)
        return "table created successfully"
        