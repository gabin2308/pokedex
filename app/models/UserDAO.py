import sqlite3
from app import app
from app.models.User import User
from app.models.UserDAOInterface import UserDAOInterface

from flask_bcrypt import bcrypt

class UserSqliteDAO(UserDAOInterface):

    def __init__(self):

        self.databasename = app.root_path + "/database.db"
        self._initTable()

    def _getDbConnection(self):
      
      connection = sqlite3.connect(self.databasename)
      connection.row_factory = sqlite3.Row
      return connection
    

    def _initTable(self):
      connection = self._getDbConnection()
      cur = connection.cursor()
      cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          username TEXT UNIQUE NOT NULL,
          password TEXT NOT NULL,
          role TEXT NOT NULL DEFAULT 'lecteur'
        )
      """)
      connection.commit()
      connection.close()

    def _generatePwdHash(self, password):
        password_bytes = password.encode('utf-8')
        hashed_bytes = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        password_hash = hashed_bytes.decode('utf-8')
        return password_hash
    #gerer les roles 
    def createUser(self, username, password, role ='lecteur'):
       connection = self._getDbConnection()
       hashed_password = self._generatePwdHash(password)
       try :
          
            connection.execute("INSERT INTO users (username, password, role) VALUES (:username, :password, :role)", {"username": username, "password": hashed_password, "role": role})
            connection.commit()

       except sqlite3.IntegrityError:
            return False
       
       finally:
          connection.close()
          return True
       
    def findByUsername(self, username):
       connection = self._getDbConnection()
       query = """
                SELECT * FROM users WHERE username = :username
        """
       user = connection.execute(query,{"username":username}).fetchone()
       connection.close()
       if user :
          user = User(user)
       return user
       
    def verifyUser(self, username, password):
       
       connection = self._getDbConnection()

       user = connection.execute("SELECT * FROM users WHERE username = :username", {"username":username}).fetchone()
       connection.close()

       if user : 
          
            password_bytes = password.encode('utf-8')
            stored_hash_bytes = user['password'].encode('utf-8')

            if bcrypt.checkpw(password_bytes, stored_hash_bytes):
                return User(user)
        
       return None
       
    def findAll(self):
        connection = self._getDbConnection()

        users = connection.execute("SELECT * FROM users").fetchall()

        instances = list()

        for user in users:
            instances.append(User(dict(user)))
        connection.close()
        return instances