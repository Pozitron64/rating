from model.Shop_model import Shop_model
import random


class Shop():
	def __init__(self,user,dungeon):
		self.user = user
		self.dungeon = dungeon

		self.start()


	def get_shop_by_id(self,shop_id):
		try:
			return Shop_model().get(id=shop_id)
		except:
			raise Exception('магазина нет')
		

	def start(self):
		try:
			self.shop = self.get_shop_by_id(self.dungeon.Dungeon_model.id_shop)
		except:
			defolt = ['аптечка','энергетик']
			rare = ['аптечка','энергетик']
			self.product1 = random.choice(defolt)
			self.product2 = random.choice(defolt)
			self.product3 = random.choice(rare)

			shop = Shop_model.create(
				product1 = self.product1,
				product2 = self.product2,
				product3 = self.product3,
				count_product1 = 1,
				count_product2 = 1,
				count_product3 = 1,
			)   
			self.dungeon.id_shop = shop.id
			self.dungeon.save()
			self.shop = self.get_shop_by_id(self.dungeon.id_shop)


	def buy(self, product):
		if product == 'аптечка':
			self.dungeon.Dungeon_model = self.user.take_dungeon_money(100)
			self.dungeon.Dungeon_model.count_kit+=1
			self.dungeon.Dungeon_model.save()
		elif product == 'энергетик':
			self.dungeon.Dungeon_model = self.user.take_dungeon_money(100)
			self.dungeon.Dungeon_model.count_energetik+=1
			self.dungeon.Dungeon_model.save()


	def check_product(self, product):
		if product == 'product1':
			self.take_product1()
		elif product == 'product2':
			self.take_product2()
		elif product == 'product3':
			self.take_product3()

			
	def buy_product1(self):
		if self.shop.count_product1> 0:
			self.buy(self.shop.product1)
			self.shop.count_product1 = self.shop.count_product1 - 1
			self.shop.save()
			return self.shop.product1
		else:
			raise Exception('товара нет в наличии')
		

	def buy_product2(self):
		if self.shop.count_product2> 0:
			self.buy(self.shop.product2)
			self.shop.count_product2 = self.shop.count_product2 - 1
			self.shop.save()
			return self.shop.product2
		else:
			raise Exception('товара нет в наличии')


	def buy_product3(self):
		if self.shop.count_product3> 0:
			self.buy(self.shop.product3)
			self.shop.count_product3 = self.shop.count_product3 - 1
			self.shop.save()
			return self.shop.product3
		else:
			raise Exception('товара нет в наличии')


	def end(self):
		self.shop.delete_instance()
		self.dungeon.Dungeon_model.id_shop =0
		self.dungeon.Dungeon_model.save()
