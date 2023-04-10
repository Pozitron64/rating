from peewee import *

from model.BaseModel import BaseModel, conn



class Message_model(BaseModel):
	id = IntegerField(primary_key=True, column_name='id')
	vk_id = IntegerField(column_name='vk_id')
	name = TextField( column_name='name')
	item_type = TextField( column_name='item_type')
	damage = IntegerField( column_name='damage')
	hp =  IntegerField(column_name='hp')
	energy = IntegerField( column_name='energy')
	used = IntegerField( column_name='used')

	class Meta:
		table_name = "Item"

# if __name__ =="__main__":
# 	conn.create_tables([Character])