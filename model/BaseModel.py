import sqlite3

import peewee
from peewee import *

conn = SqliteDatabase('database.db')


class BaseModel(peewee.Model):
	class Meta:
		database = conn


