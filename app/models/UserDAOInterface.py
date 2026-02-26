class UserDAOInterface:

    def createUser(self, username,password, role = 'lecteur'):
        pass

    def findByName(self, username):

        pass

    def findByRole(self, role):
        pass    

    def verifyUser(self, username, password):
        pass

    def findAll(self):
        pass