from peewee import *

from model.BaseModel import BaseModel

class Bag(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	money = IntegerField(primary_key=False, column_name='money')
	energetik = IntegerField(primary_key=False, column_name='energetik')
	kit = IntegerField(primary_key=False, column_name='kit')
	# large = IntegerField(primary_key=False, column_name='large')

	class Meta:
		table_name = "Bag"
		