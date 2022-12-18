from peewee import *

from model.BaseModel import BaseModel

class Work_model(BaseModel):
	vk_id = IntegerField(primary_key=True, column_name='vk_id')
	status_work = TextField(column_name='status_work')
	date_start = DateTimeField(column_name='date_start')
	class Meta:
		table_name = "Work_model"