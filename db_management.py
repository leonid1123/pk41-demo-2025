import mysql.connector


class Db:
    def __init__(self):
        self.cnx = mysql.connector.connect(
            host="localhost",
            user="pk41",
            password="1234",
            database="demo_pk41"
        )
        self.cur = self.cnx.cursor()