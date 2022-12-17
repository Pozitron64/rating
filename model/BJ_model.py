from peewee import *

from model.BaseModel import BaseModel
from model.Character import Character
from utils import *

class BJ_model(BaseModel):
	class Meta:
		table_name = "BJ_model"

	vk_id = IntegerField(primary_key=True,column_name='vk_id')
	player_sum = IntegerField(column_name='player_sum')
	player_card = TextField(column_name='player_card')
	dealer_sum = IntegerField(column_name='dealer_sum')
	dealer_card = TextField(column_name='dealer_card')
	player_check_A = IntegerField(column_name='player_check_A')
	dealer_check_A = IntegerField(column_name='dealer_check_A')
	bet = IntegerField(column_name='bet')
	count_card = IntegerField(column_name='count_card')

