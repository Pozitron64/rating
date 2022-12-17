from peewee import *

from model.BaseModel import BaseModel

class Work_model(BaseModel):
	vk_id = IntegerField(primary_key=False, column_name='vk_id')
	status_work = TextField(column_name='name')
	date_start = DateTimeField(column_name='reg_date')
	class Meta:
		table_name = "Work_model"