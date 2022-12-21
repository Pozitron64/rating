from model.Character import Character
from model.ChangableValues_model import ChangableValues_model
from model.Inventory_model import Inventory_model
from datetime import datetime
from math import ceil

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
				From = '',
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
			return Character().get(name=name)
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


	def increace_damage(self):
		self.take_points
		self.user.user.damage+=1
		self.save()


	def increace_health(self):
		self.take_points
		self.user.user.health+=1
		self.save()


	def increace_energy(self):
		self.take_points
		self.user.user.energy+=1
		self.save()

	def hp_regen(self):
		self.changable_values.health_now =ceil(self.user.health_max * self.changable_values.hp_multiplier)


	def energy_regen(self):
		self.changable_values.energy_now =ceil(self.user.energy_max * self.changable_values.energy_multiplier)


	# def hp_regen(self):
	# 	self.changable_values.damage_now =ceil(self.user.damage * self.changable_values.hp_multiplier)

	def take_kit(self):
		if self.inventory.kit > 0:
			self.inventory.kit -=1
			self.save()
		else:
			raise Exception('нет аптечки')


	def take_beer(self):
		if self.inventory.beer > 0:
			self.inventory.beer -=1
			self.save()
		else:
			raise Exception('нет пива')


	def take_energetics(self):
		if self.inventory.energetics > 0:
			self.inventory.energetics -=1
			self.save()
		else:
			raise Exception('нет энергетика')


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
			raise Exception('у крысы недостаточно денег')
	

	def take_energy(self,energy):
		if self.changable_values.energy_now >= energy:
			self.changable_values.energy_now = self.changable_values.energy_now - energy
			self.save()
		else:
			raise Exception('у крысы недостаточно энергии')
	
	
	def take_points(self):
		if self.user.points > 0:
			self.user.points = self.user.points - 1
			self.save()
		else:
			raise Exception('нет очков улучшений')


	def not_fight_check(self):
		if self.user.status in 'fight':
			raise Exception('крыса дерется')


	def not_name_change_check(self):
		if self.user.status in 'name_setup':
			raise Exception('крыса меняет имя')


	def not_work_check(self):
		if self.user.status in 'work':
			raise Exception('крыса работает')