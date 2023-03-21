from peewee import *

from model.BaseModel import BaseModel


class Fight_mob_model(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	name = TextField(column_name='name')
	hp = IntegerField(column_name='hp')
	damage = IntegerField(column_name='damage')
	energy = IntegerField(column_name='energy')
	loot_money = IntegerField(column_name='loot_money')
	behaviour = TextField(column_name='behaviour')
	attack_mob = TextField(column_name='attack_mob')
	defend_mob = TextField(column_name='defend_mob')
	attack_player = TextField(column_name='attack_player')
	defend_player = TextField(column_name='defend_player')
	number_round = IntegerField(column_name='number_round')
	chat_id = IntegerField(column_name='chat_id')
	message_id = IntegerField(column_name='message_id')

	class Meta:
		table_name = "Fight_mob_model"