from peewee import *

from model.BaseModel import BaseModel

class Appearance_model(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	body = TextField(column_name='body')
	ears = TextField(column_name='ears')
	mouth = TextField(column_name='mouth')
	legs = TextField(column_name='legs')
	weapons = TextField(column_name='weapons')
	musket = TextField(column_name='musket')
	tale = TextField(column_name='tale')
	eyes = TextField(column_name='eyes')
	fone = TextField(column_name='fone')
	medal = TextField(column_name='medal')

	class Meta:
		table_name = "Appearance_model"