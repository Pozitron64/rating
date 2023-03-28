from peewee import *

from model.BaseModel import BaseModel

class Dungeon_model(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	date_start = DateTimeField(primary_key=False, column_name='date_start')
	money = IntegerField(primary_key=False, column_name='money')
	count_energetik = IntegerField(primary_key=False, column_name='count_energetik')
	count_kit = IntegerField(primary_key=False, column_name='count_kit')
	id_room = IntegerField(primary_key=False, column_name='id_room')
	id_shop = IntegerField(primary_key=False, column_name='id_shop')
	started = IntegerField(primary_key=False, column_name='started')


	class Meta:
		table_name = "Dungeon_model"
		