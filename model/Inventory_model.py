from peewee import *

from model.BaseModel import BaseModel

class Inventory_model(BaseModel):
	vk_id = IntegerField(primary_key=False, column_name='vk_id')
	kit = IntegerField(column_name='kit')
	energetic = IntegerField(column_name='energetic')
	evolve_stone = IntegerField(column_name='evolve_stone')
	beer = IntegerField(column_name='beer')
	class Meta:
		table_name = "Inventory_model"