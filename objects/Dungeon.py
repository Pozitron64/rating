# from peewee import *
# from random import randint

# from model.Dungeon_model import Dungeon_model

# class Dungeon():
# 	lvl = 0

# 	def __init__(self,user) -> None:
# 		self.type_of_room = randint(0,3)
# 		self.user =user

# 	def get_dungen_by_id(self,user_id):
# 		try:
# 			Dungeon_model().get(vk_id =user_id)
# 		except:
# 			raise Exception('Крыса не в подземелье')

# 	def start(self):
# 		Dungeon_model().create(
# 		vk_id = self.user.vk_id,
# 		dungeon_lvl = 0,
# 		room = self.type_of_room,
# 		Mob = 0
# 		)
	
# 	def monster_room():
# 		pass


# 	def treasure_room():
# 		pass


# 	def next_lvl_room():
# 		pass


# 	def bonus_room():
# 		pass


# 	def bonus_room():
# 		pass