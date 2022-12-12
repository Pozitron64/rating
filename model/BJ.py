from peewee import *

from model.BaseModel import BaseModel
from model.Character import Character
from utils import *

class BJ(BaseModel):
	class Meta:
		table_name = "BJ"

	vk_id = IntegerField(primary_key=False, column_name='vk_id')
	player_sum = IntegerField(column_name='player_sum')
	player_card = TextField(column_name='player_card')
	dealer_sum = IntegerField(column_name='dealer_sum')
	dealer_card = TextField(column_name='dealer_card')
	player_check_A = IntegerField(column_name='player_check_A')
	dealer_check_A = IntegerField(column_name='dealer_check_A')
	bet = IntegerField(column_name='bet')
	count_card = IntegerField(column_name='count_card')

	def __intit__(self,character:Character,bet):
		self.get_bj_by_id(character.user_id)
		
		
	def get_bj_by_id(self,character):
		try:
			return self.get(vk_id=character.user_id)
		except:
			self.vk_id = character.vk_id,
			self.player_sum = 0,
			self.player_card = "",
			self.dealer_sum = 0,
			self.dealer_card = "",
			self.player_check_A = 0,
			self.dealer_check_A = 0,
			self.bet = self.bet,
			self.count_card = 0	
			return self.get(vk_id=character.user_id)


	def start(self,character:Character):
		self.take_card()
		self.take_card()
		self().save()


	def player_take_card (self):
		new_card=card_generation()
		self.player_card = self.player_card + new_card[0]
		self.player_sum = self.player_sum + new_card[1],
		self.count_card+=1
		if new_card[1]==1:
			self.player_check_A=1
		self(
			player_card = self.player_card,
			player_sum = self.player_sum,
			player_check_a = self.player_check_A,
			count_card= self.count_card
		).save()

	
	def dealer_take_card (self):
		new_card=card_generation()
		self.dealer_card = self.dealer_card + new_card[0],
		self.dealer_sum = self.dealer_sum + new_card[1],
		if new_card[1]==1:
			self.dealer_check_A=1
		self(
			dealer_card = self.dealer_card + new_card[0],
			dealer_sum = self.dealer_sum + new_card[1],
			dealer_check_a = self.dealer_check_A,
		).save()


	def bust_check(self):
		if self.player_sum + self.player_check_A*10 == 21 and self.count_card == 2:
			return "BJ"
		if self.player_sum  + self.player_check_A*10 < 21:
			return True
		if self.player_sum < 21:
			return True
		else: 
			return False

	def win_check(self):

