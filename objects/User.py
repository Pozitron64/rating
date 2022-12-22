from model.Character import Character
from model.ChangableValues_model import ChangableValues_model
from model.Inventory_model import Inventory_model
from datetime import datetime

class User():
	# user = Character()
	def __init__(self,user_id) -> None:
		self.user = self.get_character_by_id(user_id)
		self.changable_values = ChangableValues_model().get(vk_id=user_id)
		self.inventory =Inventory_model().get(vk_id=user_id)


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

			ChangableValues_model().create(
				vk_id = user_id,
				health_now = 5,
				energy_now = 5,
				damage_now = 2,
				damage_multiplier = 1,
				hp_multiplier = 1,
				energy_multiplier = 1,
			)

			Inventory_model().create(
				vk_id = user_id,
				kit = 1,
				energetics = 1,
				evolve_stone = 0,
				beer = 1,
			)
			return Character().get(vk_id=user_id)

	def get_character_by_name(self, name):
		try:
			user = Character().get(name=name)
			return User(user.vk_id)
		except:
			raise Exception('крысы с таким именем нет')

	def save(self):
		self.user.save()
		self.inventory.save()
		self.changable_values.save()


	def bet_change(self,bet):
		if bet > 0:
			self.user.bet = bet
		self.save()


	def damage_evolve(self):
		self.take_evolve_stone()
		self.user.evolve_damage +=1
		self.changable_values.damage_multiplier += 0.1
		self.save()


	def health_evolve(self):
		self.take_evolve_stone()
		self.user.evolve_health +=1
		self.changable_values.health_multiplier += 0.1
		self.save()


	def energy_evolve(self):
		self.take_evolve_stone()
		self.user.evolve_energy +=1
		self.changable_values.energy_multiplier += 0.1
		self.save()


	def take_kit():
		pass
	def take_energetik():
		pass
	def take_beer():
		pass
	def take_evolve_stone(self):
		if self.inventory.evolve_stone > 0:
			self.inventory.evolve_stone -=1
			self.save()
		else:
			raise Exception('нет камня эволюции')


	def take_money(self,money):
		if self.user.money >= money:
			self.user.money = self.user.money - money
			self.save()
			return money
		else:
			raise Exception('деняг нет')


	def not_fight_check(self):
		if self.user.status in 'fight':
			raise Exception('крыса дерется')


	def not_name_change_check(self):
		if self.user.status in 'name_change':
			raise Exception('крыса меняет имя')


	def not_work_check(self):
		if self.user.status in 'work':
			raise Exception('крыса работает')