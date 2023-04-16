from peewee import *
from random import randint
from datetime import datetime
import random
from math import ceil
from Config.config_mob import mobs
from Config.Message import messages

from model.Dungeon_model import Dungeon_model
from model.Room_model import Room_model
from objects.Shop import Shop


class Dungeon():

	

	def __init__(self,user,vk_session) -> None:
		self.vk_session = vk_session
		self.user = user
		self.message =  messages[random.choice(list(messages.keys()))]
		self.start()


	def get_dungen_by_id(self,user_id):
		try:
			dungeon_model = Dungeon_model().get(vk_id = user_id)
			return dungeon_model
		except:
			raise Exception('Крыса не в подземелье')

	def start(self):
		try:
			self.Dungeon_model = self.get_dungen_by_id(self.user.user.vk_id)
			self.room = Room_model().get(id=self.Dungeon_model.id_room)
		except:
			self.create_room()
			
			Dungeon_model().create(
			vk_id = self.user.user.vk_id,
			date_start = datetime.now(),
			money = 0,
			count_energetik = 0,
			count_kit = 0,
			id_room = self.room,
			id_shop = 0,
			)
			self.Dungeon_model = Dungeon_model().get(vk_id = self.user.user.vk_id)


	def create_room(self):

		self.room = Room_model().create(
		id_message_left	 = random.choice(list(messages.keys())),
		id_message_right = random.choice(list(messages.keys())),
		id_message_now = random.choice(list(messages.keys())),
		status_room = self.find_status_room(self.message),
		checked = 0
		)
		

	def go_left(self):
		self.started_check()
		if self.user.changable_values.health_now > 0:
			mob = randint(1,10)
			if self.room.status_room == "mob" and mob in (1,10) and self.room.checked == 0:
				return self.search()
			
			self.room.checked = 0
			self.room.id_message_now= self.room.id_message_left
			self.room.id_message_left = random.choice(list(messages.keys()))
			self.room.id_message_right =random.choice(list(messages.keys()))
			self.message = messages[f'{self.room.id_message_now}']
			self.room.status_room = self.find_status_room(self.message)
			self.room.save()
		else:
			raise Exception('Нет хп для продолжения')

	def go_right(self):
		self.started_check()
		if self.user.changable_values.health_now > 0:
			mob = randint(1,10)
			if self.room.status_room == "mob" and mob in (1,10) and self.room.checked == 0:
				return self.search()

			self.room.checked = 0
			self.room.id_message_now = self.room.id_message_right
			self.room.id_message_right = random.choice(list(messages.keys()))
			self.room.id_message_left = random.choice(list(messages.keys()))
			self.message = messages[f'{self.room.id_message_now}']
			self.room.status_room = self.find_status_room(self.message)
			self.room.save()
		else:
			raise Exception('Нет хп для продолжения')


	def find_status_room(self,message):
		ranadom_list = ['treasure'] * message['treasure_chance'] + ['regeneration'] * message['regeneration_chance'] + ['stairs'] * message['stairs_chance'] + ['shop'] * message['shop_chance'] + ['mob'] * message['mob_chance'] + ['trap'] * message['trap_chance'] + ['neitral'] * message['neitral_chance'] + ['event'] * message['event_chance']
		status_room = random.choice(ranadom_list)
		return status_room
	
	def save(self):
		self.Dungeon_model.save()

	def search(self):
		self.started_check()
		if self.user.changable_values.health_now > 0:
			if self.room.checked == 0:
				self.room.checked = 1
				self.room.save()
				res = self.treasure()
				if res:
					return res
				res = self.regeneration()
				if res:
					return res
				res = self.stairs()
				if res:
					return res
				res = self.shop()
				if res:
					return res
				res = self.mob()
				if res:
					return res
				res = self.trap()
				if res:
					return res
				res = self.neitral()
				if res:
					return res
				res = self.event()
				return res
			else:
				raise Exception('Комната уже исследована')
		else:
			raise Exception('Нет хп для продолжения')

	def treasure(self):
		if self.room.status_room == 'treasure':
			items =['энергетик','аптечка']
			items += [''] * 10
			money = min(randint(10,30) * self.user.changable_values.dungeon_lvl_now,450)
			item = random.choice(items)
			count = 1

			self.Dungeon_model = self.user.give_dungeon_money(money)
			if item == 'аптечка':
				self.Dungeon_model.count_kit+=1
			if item == 'энергетик':
				self.Dungeon_model.count_energetik+=1

			# money = self.Dungeon_model.money
			self.Dungeon_model.save()

			return ['treasure',money,item,count]


	def regeneration(self):
		if self.room.status_room == 'regeneration':
			self.user.hp_regen()
			self.user.energy_regen()
			self.user.save()
			return ['regeneration']


	def stairs(self):
		if self.room.status_room == 'stairs':
			return ['stairs']


	def shop(self):
		if self.room.status_room == 'shop':
			shop = Shop(self.user,self.Dungeon_model)
			return ['shop']
		
		
	def mob(self):
		if self.room.status_room == 'mob':
			mob_list=[]
			lvl =self.user.changable_values.dungeon_lvl_now
			for i in mobs.keys():
				if mobs[i]['min_appearance_level']<=lvl and mobs[i]['max_appearance_level']>=lvl:
					mob_list.append(i)
			mob = random.choice(mob_list)

			return ['mob', mob]


	def trap(self):
		if self.room.status_room == 'trap':
			health_damage=ceil(ceil(self.user.user.health_max * self.user.changable_values.hp_multiplier) * round(random.uniform(0.1, 0.7), 2))
			energy_damage=ceil(ceil(self.user.user.energy_max * self.user.changable_values.energy_multiplier) * round(random.uniform(0.1, 0.7), 2))
			self.user.changable_values.health_now = max(self.user.changable_values.health_now - health_damage,0)
			self.user.changable_values.energy_now = max(self.user.changable_values.energy_now - energy_damage,0)
			self.user.save()
			return ['trap',health_damage,energy_damage]


	def neitral(self):
		if self.room.status_room == 'neitral':
			return ['neitral']	


	def event(self):
		if self.room.status_room == 'trap':
			return['trap']


	def go_up(self):
		self.started_check()
		if self.room.status_room == 'stairs':
			if self.user.changable_values.dungeon_lvl_now > 1:
				self.user.changable_values.dungeon_lvl_now -=1
				self.room .id_message_now = random.choice(list(messages.keys()))
				self.room.id_message_left = random.choice(list(messages.keys()))
				self.room.id_message_right =random.choice(list(messages.keys()))
				self.room.status_room = self.find_status_room(self.message)
				self.room.checked = 0
				self.room.save()
				self.user.save()
			else:
				raise Exception('Вы не можете подняться выше')
		else: 
			raise Exception('Нет лестницы')
	
	
	def go_down(self):
		self.started_check()
		if self.room.status_room == 'stairs':
			if self.user.changable_values.dungeon_lvl_now < 999:
				self.user.changable_values.dungeon_lvl_now += 1
				self.room.status_room = self.find_status_room(self.message)
				self.user.user.dungeon_lvl_max = max(self.user.user.dungeon_lvl_max,self.user.changable_values.dungeon_lvl_now)
				self.room .id_message_now = random.choice(list(messages.keys()))
				self.room.id_message_left = random.choice(list(messages.keys()))
				self.room.id_message_right =random.choice(list(messages.keys()))
				self.room.status_room = self.find_status_room(self.message)
				self.room.checked = 0
				self.room.save()
				self.user.save()
			else:
				raise Exception('Вы не можете подняться ниже')
		else:
			raise Exception('Нет лестницы')
		

	def kit_in_bag(self,user):
		if self.Dungeon_model.count_kit<5:
			user.take_kit()
			self.Dungeon_model.count_kit+=1
			self.Dungeon_model.save()
		else:
			raise Exception('слишком много аптечек')
	
	
	def kit_out_bag(self,user):
		user.take_dungeon_kit()
		user.inventory.kit+=1
		user.save()


	def energetik_in_bag(self,user):
		if self.Dungeon_model.count_energetik<5:
			user.take_energetics()
			self.Dungeon_model.count_energetik+=1
			self.Dungeon_model.save()
		else:
			raise Exception('слишком много энергетиков')


	def energetik_out_bag(self,user):
		user.take_dungeon_energetics()
		user.inventory.energetics+=1
		user.save()


	def money_in_bag(self,user):
		user.take_money(100)
		self.Dungeon_model.money+=100
		self.Dungeon_model.save()
	
	
	def money_out_bag(self,user):
		user.take_dungeon_money(100)
		user.user.money+=100
		user.save()


	def cansel(self):
			if self.Dungeon_model.started == 0:
				money =self.Dungeon_model.money
				# money += self.Dungeon_model.count_kit * 150
				# money += self.Dungeon_model.count_energetik *150

				self.user.inventory.kit+= self.Dungeon_model.count_kit
				self.user.inventory.energetics += self.Dungeon_model.count_energetik

				self.user.user.money += money
				self.user.save()
				self.Dungeon_model.delete_instance()
				self.room.delete_instance()
			else:
				raise Exception('Нельзя отменить уже начатый поход')

	def exit(self):
		self.started_check()
		if self.user.changable_values.health_now <=0:
			money =self.Dungeon_model.money

			self.user.user.money += ceil(money*0.2)
			self.user.save()
			self.Dungeon_model.delete_instance()
			self.room.delete_instance()
			money = ceil(money*0.2)

		elif self.room.status_room =='stairs' or self.user.user.premium in ('prime','admin'):
			money =self.Dungeon_model.money
			# money += self.Dungeon_model.count_kit * 150
			# money += self.Dungeon_model.count_energetik * 150

			self.user.inventory.kit+= self.Dungeon_model.count_kit
			self.user.inventory.energetics += self.Dungeon_model.count_energetik

			self.user.user.money += money
			self.user.save()
			self.Dungeon_model.delete_instance()
			self.room.delete_instance()
		else: 
			money = self.Dungeon_model.money
			# self.user += self.Dungeon_model.count_kit * 150
			# money += self.Dungeon_model.count_energetik *150
			money = ceil(money*0.8)
			self.user.user.money += ceil(self.Dungeon_model.money*0.8)
			self.user.save()
			self.Dungeon_model.delete_instance()
			self.room.delete_instance()
			money = ceil(money*0.8)
			
		return money

	def started_check(self):
		if self.Dungeon_model.started == 0:
			raise Exception('Вы еще не начали путь')


	def get_message_text(self,msg_id):
		message = messages[f'{msg_id}']['text']
		return message

