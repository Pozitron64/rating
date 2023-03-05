from peewee import *

from model.BaseModel import BaseModel


class Fight_mob_model(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	name = TextField(column_name='name')
	hp = IntegerField(column_name='hp')
	attack_value = IntegerField(column_name='attack_value')
	energy = IntegerField(column_name='energy')
	loot_money = IntegerField(column_name='loot_money')
	style_fight = TextField(column_name='style_fight')
	attack = TextField(column_name='attack')
	defend = TextField(column_name='defend')
	number_round = IntegerField(column_name='number_round')
	chat_id = IntegerField(column_name='chat_id')
	message_id = IntegerField(column_name='message_id')
	class Meta:
		table_name = "Fight_model"