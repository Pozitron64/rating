import importlib
from Config.items import items

class Item:
	def __init__(self, item_id):
		item_data = items[item_id]
		self.name = item_data['name']
		self.item_type = item_data['item_type']
		self.damage = item_data['damage']
		self.hp = item_data['hp']
		self.energy = item_data['energy']
			

	def __str__(self):
		return f"{self.item_type}: {self.name}"
