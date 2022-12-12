from peewee import *

from model.BaseModel import BaseModel

class Character(BaseModel):
	vk_id = IntegerField(primary_key=False, column_name='vk_id')
	name = TextField(column_name='name')
	lvl = IntegerField(column_name='lvl')
	premium = TextField(column_name='premium')
	id_clan = IntegerField(column_name='id_clan')
	reg_date = DateTimeField(column_name='reg_date')
	money = IntegerField(column_name='money')
	health_max = IntegerField(column_name='health_max')
	damage = IntegerField(column_name='damage')
	energy_max = IntegerField(column_name='energy_max')
	status = TextField(column_name='status')
	points = IntegerField(column_name='points')
	evolve_damage = IntegerField(column_name='evolve')
	evolve_health = IntegerField(column_name='evolve')
	evolve_energy = IntegerField(column_name='evolve')
	required = TextField(column_name='required')
	work_start = DateTimeField(column_name='work_start')
	xp = IntegerField(column_name='xp')
	bet = IntegerField(column_name='bet')
	photo_id = IntegerField(column_name='photo_id')
	number_lose = IntegerField(column_name='number_lose')
	number_win = IntegerField(column_name='number_win')

	class Meta:
		table_name = "Character"