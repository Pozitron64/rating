from model.BJ_model import BJ_model
from objects.User import User
from utils import card_generation
from math import ceil

class BlackJack:
	def __init__(self, user:User ,bet=0) -> None:
		self.status_check(user)
		if (bet < 10 or bet > 1000) and bet !=0:
			raise Exception('неверная ставка')
		user_id = user.user.vk_id
		self.user = user
		try:
			self.bj = self.get_bj_by_id(user_id)
		except:
			if bet == 0:
				raise Exception('игра еще не начата')
			else:
				BJ_model().create(
					vk_id = user_id,
					player_sum = 0,
					player_card = "",
					dealer_sum = 0 ,
					dealer_card = "",
					player_check_A = 0 ,
					dealer_check_A = 0,
					bet = bet,
					count_card = 0
					)
			self.bj = self.get_bj_by_id(user_id)


	def start(self):
		user_id = self.user.user.vk_id
		
		if self.get_bj_by_id(user_id).player_card != "":
			raise Exception('игра уже идет')

		self.user.user.bet = self.bj.bet

		try:
			self.user.take_money(self.bj.bet)
			self.player_take_card()
			self.player_take_card()
			self.dealer_take_card()
		except Exception as exception:
			if exception.args[0] == 'у крысы недостаточно денег':
				raise Exception('у крысы недостаточно денег')


	def get_bj_by_id(self,user_id):
		return BJ_model().get(vk_id=user_id)


	def player_take_card (self):
		new_card=card_generation()
		self.bj.player_card = self.bj.player_card + new_card[0]
		self.bj.player_sum = self.bj.player_sum + new_card[1]
		self.bj.count_card = self.bj.count_card + 1
		if new_card[1]==1:
			self.bj.player_check_A=10
			self.save()
		self.save()


	def dealer_take_card (self):
		new_card=card_generation()
		self.bj.dealer_card = self.bj.dealer_card + new_card[0]
		self.bj.dealer_sum = self.bj.dealer_sum + new_card[1]
		if new_card[1]==1:
			self.bj.dealer_check_A=10
			self.save()
		self.save()


	def save(self):
		self.bj.save()


	def end_game(self):
		while True:	
			if self.bj.dealer_sum + self.bj.dealer_check_A < 21:
				if self.bj.dealer_sum + self.bj.dealer_check_A < 17:
					self.dealer_take_card()
				else:
					break
			elif self.bj.dealer_sum + self.bj.dealer_check_A >21 and self.bj.dealer_sum<17:
				self.dealer_take_card()
			else:
				break

		if self.win_chek() == "win":
			self.user.user.money = self.user.user.money + self.bj.bet*2
			self.user.save()
			return "win"
		elif self.win_chek() == "BJ":
			self.user.user.money = self.user.user.money + ceil(self.bj.bet*2.5)
			self.user.save()
			return "BJ"
		elif self.win_chek() == "draw":
			self.user.user.money = self.user.user.money + self.bj.bet
			self.user.save()
			return "draw"
		elif self.win_chek() == "loss":
			return "loss"
		else: return "loss"


	def bust_check(self):
		if self.bj.player_sum + self.bj.player_check_A == 21 and self.bj.count_card == 2:
			return "BJ"
		if self.bj.player_sum  + self.bj.player_check_A <= 21:
			return True
		if self.bj.player_sum <= 21:
			return True
		else: 
			return False


	def win_chek(self):
		if self.bust_check()=='BJ':
			return 'BJ'
		elif self.bust_check():
			if self.bj.dealer_sum > 21:
					return 'win'
			elif self.bj.dealer_sum + self.bj.dealer_check_A <=21:
				if self.bj.player_check_A +self.bj.player_sum<=21:
					if self.bj.player_check_A +self.bj.player_sum > self.bj.dealer_sum + self.bj.dealer_check_A:
						return 'win'
					elif self.bj.player_check_A +self.bj.player_sum == self.bj.dealer_sum + self.bj.dealer_check_A:
						return 'draw'
					elif self.bj.player_check_A +self.bj.player_sum < self.bj.dealer_sum + self.bj.dealer_check_A:
						return 'loss'
				elif self.bj.player_sum  > self.bj.dealer_sum + self.bj.dealer_check_A:
					return 'win'
				elif self.bj.player_sum  == self.bj.dealer_sum + self.bj.dealer_check_A:
					return 'draw'
				elif self.bj.player_sum  < self.bj.dealer_sum + self.bj.dealer_check_A:
					return 'loss'
			elif self.bj.player_check_A +self.bj.player_sum<=21:
				if self.bj.player_check_A +self.bj.player_sum > self.bj.dealer_sum:
						return 'win'
				elif self.bj.player_check_A +self.bj.player_sum == self.bj.dealer_sum:
						return 'draw'
				elif self.bj.player_check_A +self.bj.player_sum < self.bj.dealer_sum:
						return 'loss'
				elif self.bj.player_sum  > self.bj.dealer_sum:
					return 'win'
				elif self.bj.player_sum  == self.bj.dealer_sum:
					return 'draw'
				elif self.bj.player_sum  < self.bj.dealer_sum:
					return 'loss'
		else:
			return 'loss'


	def status_check(self,user):
		if user.user.status in ('fight'):
			raise Exception('крыса дерется')
		if user.user.status in ('name_setup'):
			raise Exception('крыса меняет имя')
		if user.user.status in ('registration'):
			raise Exception('крыса еще не зарегистрирована')
			

	def delete_model(self):
		self.bj.delete_instance()

