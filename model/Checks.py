from peewee import *

from model.BaseModel import BaseModel

class Checks(BaseModel):
	vk_id = IntegerField(primary_key=True,column_name="vk_id")
	count_evolve_stone = IntegerField(column_name="count_evolve_stone")
	
	class Meta:
		table_name = "Checks"
