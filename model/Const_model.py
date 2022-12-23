from peewee import *

from model.BaseModel import BaseModel

class Const(BaseModel):
	name = TextField(primary_key=True, column_name='name')
	values = IntegerField(column_name='values')
	
	class Meta:
		table_name = "Const"