from peewee import *

from model.BaseModel import BaseModel

class Clan_model(BaseModel):
	id = IntegerField(primary_key=False, column_name='id')
	name = TextField(column_name='name')
	id_leader = IntegerField(column_name='id_leader')
	dreg_date = DateTimeField(column_name='dreg_date')
	class Meta:
		table_name = "Clan_model"