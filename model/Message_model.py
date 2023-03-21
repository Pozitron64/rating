from peewee import *

from model.BaseModel import BaseModel, conn



class Message_model(BaseModel):
	id = IntegerField(primary_key=True, column_name='id')
	text = TextField(column_name='text')
	chance_treasure = IntegerField(column_name='chance_treasure')
	chance_regeneration = IntegerField(column_name='chance_regeneration')
	chance_stairs = IntegerField(column_name='chance_stairs')
	chance_shop = IntegerField(column_name='chance_shop')
	chance_mob = IntegerField(column_name='chance_mob')
	chance_trap = IntegerField(column_name='chance_trap')
	chance_neitral = IntegerField(column_name='chance_neitral')
	chance_event = IntegerField(column_name='chance_event')
	

	class Meta:
		table_name = "Message"

# if __name__ =="__main__":
# 	conn.create_tables([Character])