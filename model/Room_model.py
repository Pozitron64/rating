from peewee import *

from model.BaseModel import BaseModel, conn



class Room_model(BaseModel):
	id = IntegerField(primary_key=True, column_name='id')
	id_message_left	 = IntegerField( column_name='id_message_left')
	id_message_right = IntegerField( column_name='id_message_right')
	id_message_now = IntegerField( column_name='id_message_now')
	status_room = TextField(column_name='status_room')
	checked = BooleanField(column_name='checked')

	class Meta:
		table_name = "Room"

