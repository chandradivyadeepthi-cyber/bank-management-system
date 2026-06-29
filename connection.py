import mysql.connector
class DBconnection:
  def __init__(self):
     self.mydb=mysql.connector.connect(
                            host='localhost',
                            user='root',
                            password='divya',
                            database='our_bank')
  
