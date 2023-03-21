from model.Work_model import Work_model
from utils import *
from datetime import datetime
from random import randint

class Work():

	def __init__(self,user) -> None:

		self.work1_payment = randint(20,50)
		self.work2_payment = randint(80,139)
		self.work3_payment = randint(170,240)

		self.work1_xp=5
		self.work2_xp=12
		self.work3_xp=30

		self.work1_time_in_min=15
		self.work2_time_in_min=120
		self.work3_time_in_min=480

		self.user=user
		self.status_check(user)
		try:
			self.work = self.get_work_by_id(self.user.user.vk_id)
		except:
			self.work = 0


	def get_work_by_id(self,user_id):
		return Work_model().get(vk_id=user_id)


	def start(self,type_of_work):
		try:
			self.work = self.get_work_by_id(self.user.user.vk_id)
			raise Exception('отправка уже работающей крысы на работу')
		except Exception as exception:
			if 'отправка уже работающей крысы на работу' in exception.args:
				raise Exception('отправка уже работающей крысы на работу')
			else:
				self.user.take_energy(1)
				self.user.user.status = 'work'
				self.user.save()
				Work_model().create(
						vk_id = self.user.user.vk_id,
						status_work = type_of_work,
						date_start = datetime.now()
							)
				self.work = self.get_work_by_id(self.user.user.vk_id)


	def end(self):
		try:
			self.work = self.get_work_by_id(self.user.user.vk_id)
		except:
			raise Exception('попытка вернуть крысу с работы, когда она не на работе')
		self.time_check()
		if self.work.status_work in ('work1'):
			self.user.user.money += self.work1_payment
			self.user.user.status = 'wait'
			self.user.user.xp += self.work1_xp
			self.user.save()	
			return self.work1_payment
		if self.work.status_work in ('work2'):
			self.user.user.money += self.work2_payment
			self.user.user.xp += self.work2_xp
			self.user.user.status = 'wait'
			self.user.save()	
			return self.work2_payment
		if self.work.status_work in ('work3'):
			self.user.user.xp += self.work3_xp
			self.user.user.money += self.work3_payment
			self.user.user.status = 'wait'
			self.user.save()	
			return self.work3_payment		


	def time_check(self):
		if self.work.status_work in ('work1'):
			time = self.work1_time_in_min - (datetime.now() - self.work.date_start).total_seconds()//60
			if time > 0:
				raise Exception(f'попытка вернуться с работы раньше времнени')
		if self.work.status_work in ('work2'):
			time = self.work2_time_in_min - (datetime.now() - self.work.date_start).total_seconds()//60
			if time > 0:
				raise Exception(f'попытка вернуться с работы раньше времнени')
		if self.work.status_work in ('work3'):
			time = self.work3_time_in_min - (datetime.now() - self.work.date_start).total_seconds()//60
			if time > 0:
				raise Exception(f'попытка вернуться с работы раньше времнени')


	def status_check(self,user):
		if user.user.status in ('fight'):
			raise Exception('крыса дерется')
		if user.user.status in ('name_setup'):
			raise Exception('крыса меняет имя')
		if user.user.status in ('registration'):
			raise Exception('крыса еще не зарегистрирована')


	def delete_model(self):
		self.work.delete_instance()