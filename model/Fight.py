from peewee import *

from model.BaseModel import BaseModel

class Fight(BaseModel):
	vk_id1 = IntegerField(primary_key=False, column_name='vk_id1')
	vk_id2 = IntegerField(primary_key=False, column_name='vk_id2')
	number_round = IntegerField(column_name='number_round')
	attack1 = TextField(column_name='attack1')
	attack2 = TextField(column_name='attack2')
	defend1 = TextField(column_name='defend1')
	defend2 = TextField(column_name='defend2')
	its_all = TextField(column_name='its_all')
	agree1 = TextField(column_name='agree1')
	agree2 = TextField(column_name='agree2')
	chat_id = IntegerField(column_name='chat_id')
	message_id = IntegerField(column_name='message_id')
	last_ection_time1 = DateTimeField(column_name='last_ection_time1')
	last_ection_time2 = DateTimeField(column_name='last_ection_time2')
	status_fight = TextField(column_name='status_fight')
	health_friendly1 = IntegerField(column_name='health_friendly1')
	health_friendly2 = IntegerField(column_name='health_friendly2')
	damage_friendly1 = IntegerField(column_name='damage_friendly1')
	damage_friendly2 = IntegerField(column_name='damage_friendly2')
	energy_friendly1 = IntegerField(column_name='energy_friendly1')
	energy_friendly2 = IntegerField(column_name='energy_friendly2')
	class Meta:
		table_name = "Fight"