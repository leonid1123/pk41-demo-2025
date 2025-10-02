import hashlib
import mysql.connector

cnx = mysql.connector.connect(
    host="localhost",
    user="pk41",
    password="1234",
    database="demo_pk41"
)
cur = cnx.cursor()

m = hashlib.sha256()
m.update(b"123")
user1 = "guest"
password1 = m.hexdigest()

m = hashlib.sha256()
m.update(b"qwer")
user2 = "client"
password2 = m.hexdigest()

m = hashlib.sha256()
m.update(b"qazxsw")
user3 = "manager"
password3 = m.hexdigest()

m = hashlib.sha256()
m.update(b"P@ssw0rd")
user4 = "admin"
password4 = m.hexdigest()

sql_str = "INSERT INTO users(login,password,role,name) VALUES (%s,%s,%s,%s)"
data = (
    [user1, password1, 1, "vasya"],
    [user2, password2, 2, "petya"],
    [user3, password3, 3, "masha"],
    [user4, password4, 4, "misha"]
)
cur.executemany(sql_str, data)
cnx.commit()
cur.close()
cnx.close()
