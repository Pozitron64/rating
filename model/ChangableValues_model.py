from peewee import *

from model.BaseModel import BaseModel

class ChangableValues_model(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	health_now = IntegerField(column_name='health_now')
	energy_now = IntegerField(column_name='energy_now')
	damage_now = IntegerField(column_name='damage_now')
	damage_multiplier = FloatField(column_name='damage_multiplier')
	hp_multiplier = FloatField(column_name='hp_multiplier')
	energy_multiplier = FloatField(column_name='energy_multiplier')
	dungeon_lvl_now = IntegerField( column_name='dungeon_lvl_now')
	injury = IntegerField( column_name='injury')
	class Meta:
		table_name = "ChangableValues_model"