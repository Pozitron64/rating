import sqlite3
import pymysql
import peewee
from peewee import *

# conn = peewee.MySQLDatabase(
    #     host="151.248.114.2",
    #     port=3306,
    #     user="user",
    #     password="qwerty123",
    #     database="test",
    # )

conn = peewee.MySQLDatabase(
        host="151.248.114.2",
        port=3306,
        user="user",
        password="qwerty123",
        database="main",
    )



class BaseModel(peewee.Model):
	class Meta:
		database = conn