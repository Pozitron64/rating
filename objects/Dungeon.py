from peewee import *
from random import randint
from datetime import datetime
import random
from math import ceil

from model.Dungeon_model import Dungeon_model
from model.Message_model import Message_model
from model.ChangableValues_model import ChangableValues_model
from model.Inventory_model import Inventory_model
from model.Room_model import Room_model


class Dungeon():

	def __init__(self,user) -> None:
		self.message=Message_model.select().order_by(fn.RAND()).limit(1)[0]
		self.user = user
		self.changable_values = ChangableValues_model().get(vk_id=user.user.vk_id)
		self.inventory = Inventory_model().get(vk_id=user.user.vk_id)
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
			money = self.user.user.money,
			count_energetik = self.inventory.energetics,
			count_kit = self.inventory.kit,
			id_room = self.room.id,
			)
			self.Dungeon_model = Dungeon_model().get(vk_id = self.user.user.vk_id)


	def create_room(self):

		self.room = Room_model().create(
		id_message_left	 = Message_model.select().order_by(fn.Rand()).limit(1)[0].id,
		id_message_right = Message_model.select().order_by(fn.Rand()).limit(1)[0].id,
		id_message_now = self.message,
		status_room = self.find_status_room(self.message),
		checked = 0
		)
		

	def go_left(self):
		self.room.checked = 0
		self.room.id_message_now= self.room.id_message_left
		self.room.id_message_left = Message_model.select().order_by(fn.Rand()).limit(1)[0].id
		self.room.id_message_right = Message_model.select().order_by(fn.Rand()).limit(1)[0].id
		self.message = Message_model.get(id=self.room.id_message_now)
		self.room.status_room = self.find_status_room(self.message)
		self.room.save()
		

	def go_right(self):
		self.room.checked = 0
		self.room.id_message_now = self.room.id_message_right
		self.room.id_message_right = Message_model.select().order_by(fn.Rand()).limit(1)[0].id
		self.room.id_message_left = Message_model.select().order_by(fn.Rand()).limit(1)[0].id
		self.message = Message_model.get(id=self.room.id_message_now)
		self.room.status_room = self.find_status_room(self.message)
		self.room.save()


	def find_status_room(self,message):
		ranadom_list = ['treasure'] * message.chance_treasure + ['regeneration'] * message.chance_regeneration + ['stairs'] * message.chance_stairs + ['shop'] * message.chance_shop + ['mob'] * message.chance_mob + ['trap'] * message.chance_trap + ['neitral'] * message.chance_neitral + ['event'] * message.chance_event
		status_room = random.choice(ranadom_list)
		return status_room
	

	def search(self):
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

	def treasure(self):
		if self.room.status_room == 'treasure':
			items =[]
			money = randint(1,50)
			item = random.choice(items)
			count = 1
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
			defolt = ['аптечка','энергетик']
			rare = ['аптечка','энергетик']
			product1 = random.choice(defolt)
			product2 = random.choice(defolt)
			product3 = random.choice(rare)
			return ['shop',product1,product2,product3]
		

	def mob(self):
		if self.room.status_room == 'mob':
			return ['mob']


	def trap(self):
		if self.room.status_room == 'trap':
			health_damage=ceil(ceil(self.user.user.health_max * self.changable_values.hp_multiplier) * round(random.uniform(0.1, 0.5), 2))
			energy_damage=ceil(ceil(self.user.user.energy_max * self.changable_values.energy_multiplier) * round(random.uniform(0.1, 0.5), 2))
			self.user.changable_values.health_now = self.changable_values.health_now - health_damage
			self.user.changable_values.energy_now = self.changable_values.energy_now - energy_damage
			self.user.save()
			return ['trap',health_damage,energy_damage]


	def neitral(self):
		if self.room.status_room == 'neitral':
			return ['neitral']	


	def event(self):
		if self.room.status_room == 'trap':
			return['trap']


	def go_up(self):
		if self.room.status_room == 'stairs':
			if self.user.changable_values.dungeon_lvl_now > 1:
				self.user.changable_values.dungeon_lvl_now -=1
				self.user.save()
			else:
				raise Exception('Вы не можете подняться выше')
		else: 
			raise Exception('Нет лестницы')
	
	
	def go_down(self):
		if self.room.status_room == 'stairs':
			if self.user.changable_values.dungeon_lvl_now < 999:
				self.user.changable_values.dungeon_lvl_now +=1
				self.user.user.dungeon_lvl_max = max(self.user.user.dungeon_lvl_max,self.changable_values.dungeon_lvl_now)
				self.user.save()
			else:
				raise Exception('Вы не можете подняться выше')
		else:
			raise Exception('Нет лестницы')


	def exit(self):
		if self.room.status_room =='stairs':
			pass


	def get_message_text(self,msg_id):
		message = Message_model.get(id = msg_id).text
		return message

