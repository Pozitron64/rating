import sqlite3
import pymysql
import peewee
from peewee import *

# conn = peewee.MySQLDatabase(
#         host="31.31.196.209",
#         port=3306,
#         user="u1853281_default",
#         password="12345678q",
#         database="u1853281_database_rat",
#     )

conn = peewee.MySQLDatabase(
        host="31.31.196.209",
        port=3306,
        user="u1853281_default",
        password="12345678q",
        database="u1853281_test",
    )



class BaseModel(peewee.Model):
	class Meta:
		database = conn