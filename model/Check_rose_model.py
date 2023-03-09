from peewee import *

from model.BaseModel import BaseModel

class Check_rose_model(BaseModel):
	id = AutoField(primary_key=True, column_name='id')
	vk_id_giver = IntegerField(column_name="vk_id_giver")
	vk_id_recipient = IntegerField(column_name="vk_id_recipient")
	class Meta:
		table_name = "Check_rose_model"


# column_name='vk_id_giver' column_name='vk_id_recipient'table_name = "Check_rose_model",