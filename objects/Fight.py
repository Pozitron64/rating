import math

import config
import interface
import utils
from model.Character import Character
from model.Fight_model import Fight_model
from objects.User import User


class Fight():

	def __init__(self, user):
		try:
			self.fight = self.get_fight_by_user_id(user.user.vk_id)
		except:
			self.fight = None

	def get_fight_by_user_id(self, user_id):
		try:
			return Fight_model().get(vk_id1=user_id)
		except:
			return Fight_model().get(vk_id2=user_id)

	def start(self, user, status_fight, vk_session, user2=None):
		self.status_check_start(user)
		if self.fight is None:
			if status_fight == "real":
				self.fight = self.get_fight_for_random_id()
				if self.fight is None:
					user.user.take_money(config.price_fight)
					user.user.status = "fight"
					user.save()
					Fight_model().create(
						vk_id1=user.user.vk_id,
						number_round=1,
						status_fight=status_fight,
						agree1=True,
						agree2=False
					)
					utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_fight(user))
				else:
					user.user.take_money(config.price_fight)
					self.fight.vk_id2 = user.user.vk_id
					self.fight.agree2 = True
					self.save()
					user.user.status = "fight"
					user.save()
					utils.send_some_msg(vk_session, self.fight.vk_id1,
										interface.start_fight(User(self.fight.vk_id1), user))
					utils.send_some_msg(vk_session, user.user.vk_id,
										interface.start_fight(User(self.fight.vk_id1), user))
			elif status_fight == "friendly":
				if user2.user.status == "wait":
					user.user.status = "fight"
					user.save()
					Fight_model().create(
						vk_id1=user.user.vk_id,
						vk_id2=user2.user.vk_id,
						number_round=1,
						status_fight=status_fight,
						agree1=True,
						agree2=False,
						health_friendly1=user.user.health_max,
						energy_friendly1=user.user.energy_max,
						damage_friendly1=user.user.damage
					)
					utils.send_some_msg(vk_session, user.user.vk_id,
										interface.waiting_fight(user))
					utils.send_some_msg(vk_session, user2.user.vk_id,
										interface.check_fight(user))

	def agree_fight(self, user, vk_session):
		self.status_check_start(user)
		user.user.status = "fight"
		user.save()
		self.fight.agree2 = False
		self.fight.health_friendly2 = user.user.health_max
		self.fight.energy_friendly2 = user.user.energy_max
		self.fight.damage_friendly2 = user.user.damage
		self.fight.save()
		utils.send_some_msg(vk_session, self.fight.vk_id1,
							interface.start_fight(User(self.fight.vk_id1), user))
		utils.send_some_msg(vk_session, user.user.vk_id,
							interface.start_fight(User(self.fight.vk_id1), user))

	def desagree_fight(self, user, vk_session):
		user1 = User(self.fight.vk_id1)
		user1.user.status = "wait"
		self.delete_model()

		utils.send_some_msg(vk_session, self.fight.vk_id1,
							interface.desagree_fight(user))
		utils.send_some_msg(vk_session, user.user.vk_id,
							interface.desagree_fight(user))

	def get_fight_for_random_id(self):
		duels = Fight_model.select().where(Fight_model.status_fight == "real")
		duels = duels.dicts().execute()
		res = None
		for duel in duels:
			if duel.get("vk_id2") is None:
				user = User(duel.get('vk_id1'))
				res = Fight(user)
		return res.fight

	def get_fight_for_friendly_id(self):
		duels = Fight_model.select().where(Fight_model.status_fight == "real")
		duels = duels.dicts().execute()
		res = None
		for duel in duels:
			if duel.get("vk_id2") is None:
				user = User(duel.get('vk_id1'))
				res = Fight(user)
		return res.fight

	def save(self):
		self.fight.save()

	def kick_fight(self, user, vk_session, msg):
		if self.fight.vk_id1 == user.user.vk_id:
			if self.fight.attack1 == None:
				self.fight.attack1 = msg
			elif self.fight.defend1 == None:
				self.fight.attack1 = msg
			else:
				raise Exception('Удар уже состоялся')

	def check_round(self):
		user1 = User(self.fight.vk_id1)
		user2 = User(self.fight.vk_id2)
		if self.fight.status_fight == "real":
			damage1 = user1.changable_values.damage_now
			damage2 = user2.changable_values.damage_now
			message = f"{self.fight.number_round} раунд\n=====================\n"
			if self.fight.defend2 == "ноги":
				smile2 = "&#128094;"
			if self.fight.defend2 == "голову":
				smile2 = "&#129301;"
			if self.fight.defend2 == "тело":
				smile2 = "&#128085;"
			if self.fight.attack1 != self.fight.defend2:
				if self.fight.attack1 == "ноги":
					smile1 = "&#128094;"
					user2.changable_values.energy_now -= user1.changable_values.damage_now
				if self.fight.attack1 == "голову":
					smile1 = "&#129301;"
					user2.changable_values.health_now -= user1.changable_values.damage_now
				if self.fight.attack1 == "тело":
					smile1 = "&#128085;"
					if damage2 > 1:
						damage2 = math.ceil(damage2 * config.coef_low_attack)
				message += f"{user1.user.name} ударил в {self.fight.attack1}{smile1} и попал, {user2.user.name} защищал {self.fight.defend2}{smile2}\n"
			else:
				message += f"{user2.user.name} защитил {self.fight.defend2}{smile2} от удара {user1.user.name}\n"
			if self.fight.defend2 == "ноги":
				smile1 = "&#128094;"
			if self.fight.defend2 == "голову":
				smile1 = "&#129301;"
			if self.fight.defend2 == "тело":
				smile1 = "&#128085;"
			if self.fight.attack2 != self.fight.defend1:
				if self.fight.attack2 == "ноги":
					smile2 = "&#128094;"
					user1.changable_values.energy_now -= user2.changable_values.damage_now
				if self.fight.attack2 == "голову":
					smile2 = "&#129301;"
					user1.changable_values.health_now -= user2.changable_values.damage_now
				if self.fight.attack2 == "тело":
					smile2 = "&#128085;"
					if damage1 > 1:
						damage1 = math.ceil(damage1 * config.coef_low_attack)
				message += f"{user2.user.name} ударил в {self.fight.attack2}{smile2} и попал, {user1.user.name} защищал {self.fight.defend1}{smile1}\n"
			else:
				message += f"{user1.user.name} защитил {self.fight.defend1}{smile1} от удара {user2.user.name}\n"
			user1.changable_values.damage_now = damage1
			user2.changable_values.damage_now = damage2
			if user1.changable_values.energy_now < 0:
				user1.changable_values.energy_now = 0
			if user2.changable_values.energy_now < 0:
				user2.changable_values.energy_now = 0
			user1.save()
			user2.save()

	def status_check_start(self, user):
		if user.user.status in ('name_setup'):
			raise Exception('Крыса меняет имя')
		if user.user.status in ('work'):
			raise Exception('Крыса на работе')
		if user.user.status in ('fight'):
			raise Exception('Крыса уже сражается')

	def delete_model(self):
		self.fight.delete_instance()
