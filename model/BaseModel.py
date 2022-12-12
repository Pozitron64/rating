import sqlite3
from peewee import *
conn = SqliteDatabase('database.db')
class BaseModel(Model):
	class Meta:
		database = conn