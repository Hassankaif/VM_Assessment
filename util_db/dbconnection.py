import mysql.connector

class DBConnection:
    
    def __init__(self):
        self.conn=mysql.connector.connect(
            host="localhost",
            user="root",
            password="yourpassword",
            database="appdb"
        )
        self.cursor=self.conn.cursor()
        
    def get_cursor(self):
        return self.cursor
    
    def commit(self):
        return self.conn.commit()
    
    def close(self):
        self.cursor.close()
        self.conn.close()
    
    
    