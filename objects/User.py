import requests
from model.Bag import Bag
from model.Character import Character
from model.ChangableValues_model import ChangableValues_model
from model.Fight_mob_model import Fight_mob_model
# from model.Checks import Checks
from model.Inventory_model import Inventory_model
from model.Appearance_model import Appearance_model
from model.Dungeon_model import Dungeon_model
from datetime import datetime
from math import ceil
from random import randint
from random import choice
from foto import config_foto
from objects.Work import Work
from model.Dungeon_model import Dungeon_model
from model.Fight_model import Fight_model

import config
class User():
	# user = Character()
	def __init__(self,user_id) -> None:
		self.user = self.get_character_by_id(user_id)
		self.changable_values = ChangableValues_model().get(vk_id=user_id)
		self.inventory = Inventory_model().get(vk_id=user_id)
		self.appearance = Appearance_model().get(vk_id=user_id)
		# self.checks = Checks().get(vk_id=user_id)
		self.bag = Bag().get(vk_id=user_id)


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
				status = "registration",
				points = 5,
				evolve_damage = 0,
				evolve_health = 0,
				evolve_energy = 0,
				required = "",
				xp = 0,
				bet = 1,
				photo_id = randint(457239030,457239033),
				number_lose = 0,
				number_win = 0,
				From = '',
				number_rose = 0
			)

			ChangableValues_model().create(
					vk_id = user_id,
					health_now = 5,
					energy_now = 5,
					damage_now = 2,
					damage_multiplier = 1,
					hp_multiplier = 1,
					energy_multiplier = 1,
					dungeon_lvl_now = 1,
				)

			Inventory_model().create(
				vk_id = user_id,
				kit = 1,
				energetics = 1,
				evolve_stone = 0,
				beer = 1,
				purification_potion = 1,
			)

			Appearance_model().create(
				vk_id=user_id,
				fone=f"1",
				body=f"{choice(config_foto.list_body)}",
				ears=f"{choice(config_foto.list_ears)}",
				mouth=f"{choice(config_foto.list_mouth)}",
				# legs=f"{choice(config_foto.list_legs)}",
				weapons=f"{choice(config_foto.list_weapons)}",
				musket=f"{choice(config_foto.list_musket)}",
				tale=f"{choice(config_foto.list_tale)}",
				eyes=f"{choice(config_foto.list_eyes)}",
				medal=f"None"
			)
	
			Bag().create(
				vk_id=user_id,
				kit = 0,
				energetik =0,
				money = 0,
			)   
			# self.shop = self.get_shop_by_id(self.dungeon.id_shop)

			# Checks().create(
			# 	vk_id=user_id,
			# 	count_evolve_stone = 0,
			# )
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
		self.bag.save()

	def registration(self):
		if self.user.status == 'registration':
			self.user.status = 'name_setup'
			self.save()
		else: 
			raise Exception('крыса уже заригестрирована')

	def name_setup(self,name):
		if self.user.status == 'name_setup':
			if len(name)<20:
				if ' ' not in name:
					names =Character().select(Character.vk_id,Character.name)
					for i in names:
						if i.name == name and i.vk_id != self.user.vk_id:
							raise Exception('такая крыса уже есть')
					self.user.required = name
					self.user.status = 'name_confirm'
					self.save()	
				else:
					raise Exception('имя с пробелами')
			else:
				raise Exception('слишком длиное имя')
		else:
			raise Exception('крыса не меняет имя')


	def lvl_check(self):
		if self.user.lvl == 1:
			if self.user.xp >= 10:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,10]
			return [False,10]
		elif self.user.lvl == 2:
			if self.user.xp >= 50:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,50]
			return [False,50]
		elif self.user.lvl == 3:
			if self.user.xp >= 120:
				self.user.lvl+=1
				self.user.points+=2
				if self.user.parent_id != None:
					User(self.user.parent_id).give_money(400)
				self.save()
				return [True,120]
			return [False,120]
		elif self.user.lvl == 4:
			if self.user.xp >= 300:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,300]
			return [False,300]
		elif self.user.lvl == 5:
			if self.user.xp >= 700:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,700]
			return [False,700]
		elif self.user.lvl == 6:
			if self.user.xp >= 1500:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,1500]
			return [False,1500]
		elif self.user.lvl == 7:
			if self.user.xp >= 4000:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,4000]
			return [False,4000]
		elif self.user.lvl == 8:
			if self.user.xp >= 10000:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,10000]
			return [False,10000]
		elif self.user.lvl == 9:
			if self.user.xp >= 22000:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,22000]
			return [False,22000]
		elif self.user.lvl == 10:
			if self.user.xp >= 4880:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,48800]
			return [False,48800]
		elif self.user.lvl == 11:
			if self.user.xp >= 106480:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,106480]
			return [False,106480]
		elif self.user.lvl == 12:
			if self.user.xp >= 200000:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,200000]
			return [False,200000]
		elif self.user.lvl == 13:
			if self.user.xp >= 500000:
				self.user.lvl+=1
				self.user.points+=2
				self.save()
				return [True,500000]
			return [False,500000]
		else:
			return False


	def bet_change(self,bet):
		if bet > 0:
			self.user.bet = bet
		self.save()


	def evolve(self,evolve_params):
		cost = 3000 + (self.user.evolve_damage + self.user.evolve_health + self.user.evolve_energy) * 500
		self.take_money(cost)
		if evolve_params == 'energy':
			self.user.evolve_energy +=1
			self.changable_values.energy_multiplier = round(self.changable_values.energy_multiplier+0.1,2)
		if evolve_params == 'health':
			self.user.evolve_health +=1
			self.changable_values.hp_multiplier = round(self.changable_values.hp_multiplier+0.1,2)
		if evolve_params == 'damage':
			self.user.evolve_damage +=1
			self.changable_values.damage_now = self.user.damage
			self.changable_values.damage_multiplier = round(self.changable_values.damage_multiplier+0.1,2)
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
		self.changable_values.health_now =ceil(self.user.health_max * self.changable_values.hp_multiplier * (10-self.changable_values.injury) / 10)
		self.save()


	def energy_regen(self):
		self.changable_values.energy_now =ceil(self.user.energy_max * self.changable_values.energy_multiplier * (10-self.changable_values.injury) / 10)
		self.save()


	# def hp_regen(self):
	# 	self.changable_values.damage_now =ceil(self.user.damage * self.changable_values.hp_multiplier)

	def take_kit(self):
		if self.inventory.kit > 0:
			self.inventory.kit -=1
			self.save()
		else:
			raise Exception('нет аптечки')
		

	def take_bag_kit(self):
		if self.bag.kit >= 1:
			self.bag.kit -=1
			self.bag.save()
		else:
			raise Exception('нет аптечки данж')


	def take_beer(self):
		if self.inventory.beer > 0:
			self.inventory.beer -=1
			self.save()
		else:
			raise Exception('нет пива')


	def take_purification_potion(self):
		if self.inventory.purification_potion > 0:
			self.inventory.purification_potion -=1
			self.save()
		else:
			raise Exception('нет зелья очищения')


	def take_energetics(self):
		if self.inventory.energetics > 0:
			self.inventory.energetics -=1
			self.save()
		else:
			raise Exception('нет энергетика')
		

	def take_bag_energetik(self):
		if self.bag.energetik >= 1:
				self.bag.energetik -=1
				self.bag.save()
		else:
			raise Exception('нет энергетика данж')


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


	def buy(self,money):
		response = requests.post(f'https://api.vk.com/method/groups.isMember?access_token={config.vkToken}&group_id={config.group_id}&user_id={self.user.vk_id}&v=5.131&extended=0')
		if response.text == '{"response":1}':
			money *= 0.9
		if self.user.money >= money:
			self.user.money = self.user.money - money
			self.save()
			return money
		else:
			raise Exception('у крысы недостаточно денег')
		

	def give_money(self,money,prime_check=False):
		multiply = 1.25
		if prime_check:
			if self.prime_check():
				money = ceil(money * multiply)
		self.user.money = self.user.money + money
		self.save()
		return money
		

	def give_xp(self,xp,prime_check = False):
		multiply = 1.25
		if prime_check:
			if self.prime_check():
				xp = ceil(xp*multiply)
		self.user.xp = self.user.xp + xp
		self.save() 
		return xp


	def take_bag_money(self, money):
			if self.bag.money >= money:
					self.bag.money -= money
					self.bag.save()
			else:
				raise Exception('у крысы недостаточно денег')
			

	def give_bag_money(self, money, prime_check = False):
		multiply = 1.25
		if prime_check:
			if self.prime_check():
				money =ceil(money * multiply)
		self.bag.money = self.bag.money + money
		self.bag.save()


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


	def reset_points(self):
		self.user.points = (self.user.lvl-1)*2 +5
		self.user.health_max = 5
		self.user.damage = 2
		self.user.energy_max = 5
		self.changable_values.health_now = 5
		self.changable_values.energy_now = 5
		self.changable_values.damage_now = 2
		self.save()


	

	def reset_evolve(self):
		self.inventory.evolve_stone = self.user.evolve_damage + self.user.evolve_health + self.user.evolve_energy 
		self.user.money = self.inventory.evolve_stone * 3000
		self.inventory.evolve_stone = 0
		self.user.evolve_damage =0
		self.user.evolve_health =0
		self.user.evolve_energy =0
		self.changable_values.health_now = self.user.health_max
		self.changable_values.energy_now = self.user.energy_max
		self.changable_values.damage_now = self.user.damage
		self.changable_values.damage_multiplier = 1
		self.changable_values.hp_multiplier= 1
		self.changable_values.energy_multiplier =1
		self.save()
	

	def dungeon_lvl_change(self,arg):
		if arg == "up":
			if self.changable_values.dungeon_lvl_now == 1:
				self.changable_values.dungeon_lvl_now = 5
			elif self.changable_values.dungeon_lvl_now < self.user.dungeon_lvl_max:
				self.changable_values.dungeon_lvl_now += 5
			else:
				raise Exception('ты еще не бывал на уровнях ниже')

		elif arg == "down":
			if self.changable_values.dungeon_lvl_now > 5:
				self.changable_values.dungeon_lvl_now -= 5
			elif self.changable_values.dungeon_lvl_now <= 5:
				self.changable_values.dungeon_lvl_now = 1
			else:
				raise Exception('Вы не можете подняться выше')
		self.save()



	def add_item_to_bag(self, item_type):
		if item_type == 'kit':
			if self.bag.kit < 5:
				self.take_kit()
				self.bag.kit += 1
				self.bag.save()
			else:
				raise Exception('слишком много аптечек')
		elif item_type == 'energetik':
			if self.bag.energetik < 5:
				self.take_energetics()
				self.bag.energetik += 1
				self.bag.save()
			else:
				raise Exception('слишком много энергетиков')
		elif item_type == 'money':
			self.take_money(100)
			self.bag.money += 100
			self.bag.save()
		else:
			raise Exception('нет такого типа предметов')


	def remove_item_from_bag(self, item_type):
		if item_type == 'kit':
			self.take_bag_kit()
			self.inventory.kit += 1
			self.user.save()
		elif item_type == 'energetik':
			self.take_bag_energetik()
			self.inventory.energetics += 1
			self.user.save()
		elif item_type == 'money':
			self.take_bag_money(100)
			self.user.money += 100
			self.user.save()
		else:
			raise Exception('нет такого типа предметов')
	

	def not_fight_check(self):
		try:
			Fight_model().get(vk_id1=self.user.vk_id)
			raise Exception('крыса дерется')
		except Exception as e:
			if 'крыса дерется' in e.args:
				raise Exception('крыса дерется')
		try:
			Fight_model().get(vk_id2=self.user.vk_id)
			raise Exception('крыса дерется')
		except Exception as e:
			if 'крыса дерется' in e.args:
				raise Exception('крыса дерется')
		try:
			Fight_mob_model().get(vk_id=self.user.vk_id)
			raise Exception('крыса дерется')
		except Exception as e:
			if 'крыса дерется' in e.args:
				raise Exception('крыса дерется')


	def not_name_change_check(self):
		if self.user.status in 'name_setup':
			raise Exception('крыса меняет имя')


	def not_work_check(self):
		work = Work(self)
		if work.work != 0:
			raise Exception('крыса работает')


	def not_dungeon_check(self):
		try:
			dungeon_model = Dungeon_model().get(vk_id = self.user.vk_id)
			raise Exception('крыса в подземелье')
		except Exception as e:
			if 'крыса в подземелье' in e.args:
				raise Exception('крыса в подземелье')


	def rat_in_dungeon(self):
		try:
			dungeon_model = Dungeon_model().get(vk_id = self.user.vk_id)
			return dungeon_model
		except:
			raise Exception('крыса не в подземелье')


	def not_registration_check(self):
		if self.user.status in 'registration':
			raise Exception('крыса еще не зарегистрирована')
		
	def prime_check(self):
		if self.user.premium in ('prime', 'admin'):
			return True
		else:
			return False
		

	def not_in_check(self,*args):
		if 'registration' in args:
			if self.user.status == 'registration':
				raise Exception('крыса еще не зарегистрирована')
			
		if 'dungeon' in args:
			try:
				dungeon_model = Dungeon_model().get(vk_id = self.user.vk_id)
				raise Exception('крыса в подземелье')
			except Exception as e:
				if 'крыса в подземелье' in e.args:
					raise Exception('крыса в подземелье')
		if 'work' in args:
			work = Work(self)
			if work.work != 0:
				raise Exception('крыса работает')
			
		if 'name_setup' in args:
			if self.user.status == 'name_setup':
				raise Exception('крыса меняет имя')
			
		if 'fight' in args:
			try:
				Fight_model().get(vk_id1=self.user.vk_id)
				raise Exception('крыса дерется')
			except Exception as e:
				if 'крыса дерется' in e.args:
					raise Exception('крыса дерется')
			try:
				Fight_model().get(vk_id2=self.user.vk_id)
				raise Exception('крыса дерется')
			except Exception as e:
				if 'крыса дерется' in e.args:
					raise Exception('крыса дерется')
			try:
				Fight_mob_model().get(vk_id=self.user.vk_id)
				raise Exception('крыса дерется')
			except Exception as e:
				if 'крыса дерется' in e.args:
					raise Exception('крыса дерется')

	def delete(self):
		try:
			self.user.delete_instance()
		except:
			pass
		try:
			self.changable_values.delete_instance()
		except:
			pass
		try:
			self.appearance.delete_instance()
		except:
			pass
		try:
			self.bag.delete_instance()
		except:
			pass
		try:
			self.inventory.delete_instance()
		except:
			pass


			

	
