from peewee import *

from model.BaseModel import BaseModel

class Inventory_model(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	kit = IntegerField(column_name='kit')
	energetics = IntegerField(column_name='energetics')
	evolve_stone = IntegerField(column_name='evolve_stone')
	beer = IntegerField(column_name='beer')
	purification_potion = IntegerField(column_name='purification_potion')
	class Meta:
		table_name = "Inventory_model"