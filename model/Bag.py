from peewee import *

from model.BaseModel import BaseModel

class Bag(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	money = IntegerField(column_name='money')
	energetik = IntegerField(column_name='energetik')
	kit = IntegerField(column_name='kit')
	

	class Meta:
		table_name = "Bag"
		