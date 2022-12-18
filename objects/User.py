from model.Character import Character
from datetime import datetime

class User():
	# user = Character()
	def __init__(self,user_id) -> None:
		self.user = self.get_character_by_id(user_id)


	def get_character_by_id(self,user_id):
		try:
			return Character().get(vk_id=user_id)
		except:
			Character.create(
				vk_id = user_id,
				name = "Крыса",
				lvl = 1,
				premium = "defolt",
				id_clan = 0,
				reg_date = datetime.now(),
				money = 50,
				health_max = 5,
				damage = 2,
				energy_max = 5,
				status = "name_setup",
				points = 5,
				evolve_damage = 0,
				evolve_health = 0,
				evolve_energy = 0,
				required = "",
				xp = 0,
				bet = 1,
				photo_id = 0,
				number_lose = 0,
				number_win = 0,
				)
			return Character().get(vk_id=user_id)

	def save(self):
		self.user.save()

	def bet_change(self,bet):
		if bet > 0:
			self.user.bet = bet
		self.save()

	def take_money(self,money):
		if self.user.money >= money:
			self.user.money = self.user.money - money
			self.save()
			return money
		else:
			raise Exception('деняг нет')