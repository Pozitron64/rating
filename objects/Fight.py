import math
from datetime import datetime
import config
import interface
import utils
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

	def start(self, user, status_fight, vk_session, user2=None, chat_id=None):
		if self.fight is None:
			if status_fight == "real":
				self.status_check_real_start(user)
				if user.changable_values.health_now < math.ceil(user.user.health_max * user.changable_values.hp_multiplier / 2):
					raise Exception("мало здоровья")
				self.fight = self.get_fight_for_random_id()
				if self.fight is None:
					user.take_money(config.price_fight)
					user.user.status = "fight"
					user.changable_values.damage_now = math.ceil(
						user.user.damage * user.changable_values.damage_multiplier)
					user.save()
					if chat_id == None:
						Fight_model().create(
							vk_id1=user.user.vk_id,
							number_round=1,
							status_fight=status_fight,
							agree1=1,
							agree2=0,

						)
					else:
						Fight_model().create(
							vk_id1=user.user.vk_id,
							number_round=1,
							status_fight=status_fight,
							agree1=1,
							agree2=0,
							chat_id=chat_id
						)
					self.fight = self.get_fight_for_random_id()
					try:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_fight(user))
					except Exception as e:
						if e.code == 901:
							user.user.status = "wait"
							user.give_money(config.price_fight)
							user.save()
							self.delete_model()
							utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface(
								"Ты не можешь сражаться пока не напишешь боту - https://vk.com/theratbot"), chat_id)
				else:
					try:
						user.take_money(config.price_fight)
						user.changable_values.damage_now = math.ceil(
							user.user.damage * user.changable_values.damage_multiplier)
						user.save()
						if (self.fight.chat_id is not None):
							message_id = vk_session.method('messages.send',
														   {'peer_ids': [chat_id + 2000000000],
															'message': interface.start_fight(User(self.fight.vk_id1),
																							 User(
																								 self.fight.vk_id2)).get(
																'msg'),
															'random_id': 0})[0].get("conversation_message_id")
							self.fight.message_id = message_id
						utils.send_some_msg(vk_session, user.user.vk_id,
											interface.start_fight(User(self.fight.vk_id1), user))
						utils.send_some_msg(vk_session, self.fight.vk_id1,
											interface.start_fight(User(self.fight.vk_id1), user))

						self.fight.vk_id2 = user.user.vk_id
						self.fight.agree2 = 1
						self.fight.last_ection_time1 = datetime.now()
						self.fight.last_ection_time2 = datetime.now()
						self.save()
						user.user.status = "fight"
						user.save()
					except Exception as e:
						if e.code == 901:
							utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface(
								"Ты не можешь сражаться пока не напишешь боту - https://vk.com/theratbot"), chat_id)
						else:
							raise e

			elif status_fight == "friendly":
				self.status_check_friendly_start(user)
				try:
					user2.not_dungeon_check()
				except:
					utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Твой соперник в поздемелье и пока не может сражаться"))
					return
				if user2.user.status == "wait" or user2.user.status == "work":
					if chat_id == None:
						Fight_model().create(
							vk_id1=user.user.vk_id,
							vk_id2=user2.user.vk_id,
							number_round=1,
							status_fight=status_fight,
							agree1=1,
							agree2=0,
							health_friendly1=math.ceil(user.user.health_max * user.changable_values.hp_multiplier),
							energy_friendly1=math.ceil(user.user.energy_max * user.changable_values.energy_multiplier),
							damage_friendly1=math.ceil(user.user.damage * user.changable_values.damage_multiplier)
						)
					else:
						Fight_model().create(
							vk_id1=user.user.vk_id,
							vk_id2=user2.user.vk_id,
							number_round=1,
							status_fight=status_fight,
							agree1=1,
							agree2=0,
							chat_id=chat_id,
							health_friendly1=math.ceil(user.user.health_max * user.changable_values.hp_multiplier),
							energy_friendly1=math.ceil(user.user.energy_max * user.changable_values.energy_multiplier),
							damage_friendly1=math.ceil(user.user.damage * user.changable_values.damage_multiplier)
						)
					utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_fight(user))
					utils.send_some_msg(vk_session, user2.user.vk_id, interface.check_fight(user))
				else:
					utils.send_some_msg(vk_session, user.user.vk_id, interface.enemy_not_fight())

	def check_time(self, user, vk_session):
		if self.fight.status_fight == "real":
			if self.fight.agree2 == "1" and self.fight.agree1 == "1":
				who1 = False
				who2 = False
				if (
						datetime.now() - self.fight.last_ection_time1).total_seconds() > config.time_for_turn_minute * 60 and self.fight.defend1 is None:
					who1 = True
				if (
						datetime.now() - self.fight.last_ection_time2).total_seconds() > config.time_for_turn_minute * 60 and self.fight.defend2 is None:
					who2 = True
				if who1 and who2:
					user1 = User(self.fight.vk_id1)
					user2 = User(self.fight.vk_id2)
					user1.user.status = "wait"
					user2.user.status = "wait"
					user1.give_money(config.price_fight)
					user2.give_money(config.price_fight)
					user1.user.number_lose += 1
					user2.user.number_lose += 1
					user1.save()
					user2.save()
					if self.fight.chat_id is not None:
						utils.edit_some_msg(vk_session, self.fight.chat_id,
											"Оба соперника просрочили время, бой окончен", self.fight.message_id, True)
					self.delete_model()
					utils.send_some_msg(vk_session, user1.user.vk_id, interface.defoult_interface_with_key(
						"Оба соперника просрочили время, бой окончен"))
					utils.send_some_msg(vk_session, user2.user.vk_id, interface.defoult_interface_with_key(
						"Оба соперника просрочили время, бой окончен"))
					utils.send_some_msg(vk_session, user1.user.vk_id, interface.defoult_interface_with_key(
						f"Каждому вернулось по {config.price_fight} 🧀 хавчика"))
					utils.send_some_msg(vk_session, user2.user.vk_id, interface.defoult_interface_with_key(
						f"Каждому вернулось по {config.price_fight} 🧀 хавчика"))
				elif who1:
					user1 = User(self.fight.vk_id1)
					user2 = User(self.fight.vk_id2)
					user1.user.status = "wait"
					user2.user.status = "wait"
					user2.give_money(config.price_fight * 1.7)
					user1.user.number_lose += 1
					user2.user.number_win += 1
					user1.save()
					user2.save()
					if self.fight.chat_id is not None:
						utils.edit_some_msg(vk_session, self.fight.chat_id,
											f"{user1.user.name} просрочил время, {user2.user.name} выиграл бой",
											self.fight.message_id, True)
					self.delete_model()
					utils.send_some_msg(vk_session, user1.user.vk_id,
										interface.defoult_interface_with_key(
											"Твой крысюк просрочил время и проиграл бой"))
					utils.send_some_msg(vk_session, user2.user.vk_id,
										interface.defoult_interface_with_key(
											f"{user1.user.name} просрочил время, ты выиграл бой"))
					utils.send_some_msg(vk_session, user1.user.vk_id, interface.defoult_interface_with_key(
						f"{user2.user.name} выиграл {int(config.price_fight * 1.7)} 🧀 хавчика"))
				elif who2:
					user1 = User(self.fight.vk_id1)
					user2 = User(self.fight.vk_id2)
					user1.user.status = "wait"
					user2.user.status = "wait"
					user1.give_money(config.price_fight * 1.7)
					user1.user.number_win += 1
					user2.user.number_lose += 1
					user1.save()
					user2.save()
					if self.fight.chat_id is not None:
						utils.edit_some_msg(vk_session, self.fight.chat_id,
											f"{user2.user.name} просрочил время, {user1.user.name} выиграл бой",
											self.fight.message_id, True)
					self.delete_model()
					utils.send_some_msg(vk_session, user2.user.vk_id,
										interface.defoult_interface_with_key(
											"Твой крысюк просрочил время и проиграл бой"))
					utils.send_some_msg(vk_session, user1.user.vk_id,
										interface.defoult_interface_with_key(
											f"{user2.user.name} просрочил время, ты выиграл бой"))
					utils.send_some_msg(vk_session, user2.user.vk_id, interface.defoult_interface_with_key(
						f"{user1.user.name} выиграл {int(config.price_fight * 1.7)} 🧀 хавчика"))
				else:
					utils.send_some_msg(vk_session, user.user.vk_id,
										interface.defoult_interface("Не бугурти, у соперника ещё есть время"))

	def agree_fight(self, user, vk_session):
		self.status_check_friendly_start(user)
		self.fight.agree2 = "1"
		self.fight.health_friendly2 = math.ceil(user.user.health_max * user.changable_values.hp_multiplier)
		self.fight.energy_friendly2 = math.ceil(user.user.energy_max * user.changable_values.energy_multiplier)
		self.fight.damage_friendly2 = math.ceil(user.user.damage * user.changable_values.damage_multiplier)
		if self.fight.chat_id != None:
			message_id = vk_session.method('messages.send',
										   {'peer_ids': [self.fight.chat_id + 2000000000],
											'message': interface.start_fight(User(self.fight.vk_id1),
																			 User(self.fight.vk_id2)).get('msg'),
											'random_id': 0})[0].get("conversation_message_id")
			self.fight.message_id = message_id
		self.fight.save()
		utils.send_some_msg(vk_session, self.fight.vk_id1,
							interface.start_friendly_fight(User(self.fight.vk_id1), user, self))
		utils.send_some_msg(vk_session, user.user.vk_id,
							interface.start_friendly_fight(User(self.fight.vk_id1), user, self))

	def desagree_fight(self, user, vk_session):
		if self.fight.agree2 == "0":
			if self.fight.chat_id is not None:
				utils.edit_some_msg(vk_session, self.fight.chat_id,
									f"{user.user.name} не принял вызов",
									self.fight.message_id, True)
			self.delete_model()
			utils.send_some_msg(vk_session, self.fight.vk_id1,
								interface.desagree_fight(user))
			utils.send_some_msg(vk_session, user.user.vk_id,
								interface.desagree_fight(user))
		else:
			utils.send_some_msg(vk_session, user.user.vk_id,
								interface.error_cancel_fight())

	def cancel_fight(self, user, vk_session):
		if self.fight.status_fight == "real":
			if self.fight.agree2 == "0":
				user1 = User(self.fight.vk_id1)
				user1.user.status = "wait"
				user1.user.money += config.price_fight
				user1.save()
				utils.send_some_msg(vk_session, user.user.vk_id,
									interface.cancel_fight())
				self.delete_model()
				if self.fight.vk_id2 is not None:
					utils.send_some_msg(vk_session, self.fight.vk_id2,
										interface.desagree_fight(user))
			else:
				utils.send_some_msg(vk_session, user.user.vk_id,
									interface.error_cancel_fight())
		else:
			user1 = User(self.fight.vk_id1)
			user2 = User(self.fight.vk_id2)
			utils.send_some_msg(vk_session, user1.user.vk_id,
								interface.desagree_fight(user))
			utils.send_some_msg(vk_session, user2.user.vk_id,
								interface.desagree_fight(user))
			self.delete_model()

	def get_fight_for_random_id(self):
		duels = Fight_model.select().where(Fight_model.status_fight == "real")
		duels = duels.dicts().execute()
		res = None
		for duel in duels:
			if duel.get("vk_id2") is None:
				user = User(duel.get('vk_id1'))
				res = Fight(user)
				return res.fight
		return res

	def save(self):
		self.fight.save()

	def kick_fight(self, user, vk_session, msg):
		if msg == 'голова':
			msg = 'голову'
		if self.fight.agree1 != "1" or self.fight.agree2 != "1":
			raise Exception('пока никто не принял вызов')
		if self.fight.status_fight == "real":
			if self.fight.vk_id1 == user.user.vk_id:
				self.fight.last_ection_time1 = datetime.now()
				if self.fight.attack1 not in ('голову', 'тело', 'ноги', 'голова'):
					self.fight.attack1 = msg
					if user.changable_values.energy_now <= 0:
						self.fight.defend1 = "ничего"
						utils.send_some_msg(vk_session, user.user.vk_id, interface.none_defend_fight())
						if self.fight.defend2 in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
							self.check_round(vk_session)
						else:
							utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_move())
					else:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.defend_fight())
				elif self.fight.defend1 not in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
					self.fight.defend1 = msg
					if self.fight.defend2 in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
						self.check_round(vk_session)
					else:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_move())
			elif self.fight.vk_id2 == user.user.vk_id:
				self.fight.last_ection_time2 = datetime.now()
				if self.fight.attack2 not in ('голову', 'тело', 'ноги', 'голова'):
					self.fight.attack2 = msg
					if user.changable_values.energy_now <= 0:
						self.fight.defend2 = "ничего"
						utils.send_some_msg(vk_session, user.user.vk_id, interface.none_defend_fight())
						if self.fight.defend1 in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
							self.check_round(vk_session)
						else:
							utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_move())
					else:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.defend_fight())
				elif self.fight.defend2 not in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
					self.fight.defend2 = msg
					if self.fight.defend1 in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
						self.check_round(vk_session)
					else:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_move())
		if self.fight.status_fight == "friendly":
			if self.fight.vk_id1 == user.user.vk_id:
				if self.fight.attack1 not in ('голову', 'тело', 'ноги', 'голова'):
					self.fight.attack1 = msg
					if self.fight.energy_friendly1 <= 0:
						self.fight.defend1 = "ничего"
						utils.send_some_msg(vk_session, user.user.vk_id, interface.none_defend_fight())
						if self.fight.defend2 in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
							self.check_round(vk_session)
						else:
							utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_move_friendly_fight())
					else:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.defend_fight())
				elif self.fight.defend1 not in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
					self.fight.defend1 = msg
					if self.fight.defend2 in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
						self.check_round(vk_session)
					else:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_move_friendly_fight())
			elif self.fight.vk_id2 == user.user.vk_id:
				if self.fight.attack2 not in ('голову', 'тело', 'ноги', 'голова'):
					self.fight.attack2 = msg
					if self.fight.energy_friendly2 <= 0:
						self.fight.defend2 = "ничего"
						utils.send_some_msg(vk_session, user.user.vk_id, interface.none_defend_fight())
						if self.fight.defend1 in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
							self.check_round(vk_session)
						else:
							utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_move_friendly_fight())
					else:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.defend_fight())
				elif self.fight.defend2 not in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
					self.fight.defend2 = msg
					if self.fight.defend1 in ('голову', 'тело', 'ноги', 'ничего', 'голова'):
						self.check_round(vk_session)
					else:
						utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_move_friendly_fight())
		self.save()

	def check_round(self, vk_session):
		user1 = User(self.fight.vk_id1)
		user2 = User(self.fight.vk_id2)
		if self.fight.status_fight == "real":
			damage1 = user1.changable_values.damage_now
			damage2 = user2.changable_values.damage_now
			message = f"{self.fight.number_round} раунд\n=====================\n"
			if self.fight.defend2 == "ноги":
				smile2 = "&#128094;"
			if self.fight.defend2 == "голову" or self.fight.defend2 == "голова":
				smile2 = "&#129301;"
			if self.fight.defend2 == "тело":
				smile2 = "&#128085;"
			if self.fight.defend2 == "ничего":
				smile2 = "&#128563;"
			if self.fight.attack1 != self.fight.defend2:
				if self.fight.attack1 == "ноги":
					smile1 = "&#128094;"
					user2.changable_values.energy_now -= user1.changable_values.damage_now
				if self.fight.attack1 == "голову" or self.fight.attack1 == "голова":
					smile1 = "&#129301;"
					user2.changable_values.health_now -= user1.changable_values.damage_now
				if self.fight.attack1 == "тело":
					smile1 = "&#128085;"
					if damage2 > 1:
						damage2 -= math.ceil(damage2 * config.coef_low_attack)
				message += f"{user1.user.name} ударил в {self.fight.attack1}{smile1} и попал, {user2.user.name} защищал {self.fight.defend2}{smile2}\n"
			else:
				message += f"{user2.user.name} защитил {self.fight.defend2}{smile2} от удара {user1.user.name}\n"
			if self.fight.defend1 == "ноги":
				smile1 = "&#128094;"
			if self.fight.defend1 == "голову" or self.fight.defend1 == "голова":
				smile1 = "&#129301;"
			if self.fight.defend1 == "тело":
				smile1 = "&#128085;"
			if self.fight.defend1 == "ничего":
				smile1 = "&#128563;"
			if self.fight.attack2 != self.fight.defend1:
				if self.fight.attack2 == "ноги":
					smile2 = "&#128094;"
					user1.changable_values.energy_now -= user2.changable_values.damage_now
				if self.fight.attack2 == "голову" or self.fight.attack2 == "голова":
					smile2 = "&#129301;"
					user1.changable_values.health_now -= user2.changable_values.damage_now
				if self.fight.attack2 == "тело":
					smile2 = "&#128085;"
					if damage1 > 1:
						damage1 -= math.ceil(damage1 * config.coef_low_attack)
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
			message += f'Характеристики {user1.user.name}\n' \
					   f'&#128298; Урон: {user1.changable_values.damage_now} / {math.ceil(user1.user.damage * user1.changable_values.damage_multiplier)} \n ' \
					   f'&#10084; Здоровье: {user1.changable_values.health_now} / {math.ceil(user1.user.health_max * user1.changable_values.hp_multiplier)} \n' \
					   f'&#9889; Энергия: {user1.changable_values.energy_now} / {math.ceil(user1.user.energy_max * user1.changable_values.energy_multiplier)} \n' \
					   f'\nХарактеристики {user2.user.name}\n' \
					   f'&#128298; Урон: {user2.changable_values.damage_now} / {math.ceil(user2.user.damage * user2.changable_values.damage_multiplier)} \n' \
					   f'&#10084; Здоровье: {user2.changable_values.health_now} / {math.ceil(user2.user.health_max * user2.changable_values.hp_multiplier)} \n' \
					   f'&#9889; Энергия: {user2.changable_values.energy_now} / {math.ceil(user2.user.energy_max * user2.changable_values.energy_multiplier)} \n'

			if user1.changable_values.health_now > 0 and user2.changable_values.health_now > 0:
				self.fight.attack1 = None
				self.fight.attack2 = None
				self.fight.defend1 = None
				self.fight.defend2 = None
				self.fight.number_round += 1
				self.fight.last_ection_time1 = datetime.now()
				self.fight.last_ection_time2 = datetime.now()
				self.save()
				if self.fight.chat_id is not None:
					utils.edit_some_msg(vk_session, self.fight.chat_id,
										message,
										self.fight.message_id, True)
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.round_fight(message))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.round_fight(message))

			if user1.changable_values.health_now <= 0 and user2.changable_values.health_now <= 0:
				user1.changable_values.health_now = 0
				user2.changable_values.health_now = 0
				user1.user.status = "wait"
				user2.user.status = "wait"
				user1.give_money(config.price_fight)
				user2.give_money(config.price_fight)
				user1.save()
				user2.save()
				message += f"\nМежду {user1.user.name} и {user2.user.name} случилась ничья"
				if self.fight.chat_id is not None:
					utils.edit_some_msg(vk_session, self.fight.chat_id,
									message,
									self.fight.message_id, True)
				self.delete_model()
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.end_fight(message))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.end_fight(message))
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.defoult_interface_with_key(
					f"Каждому вернулось по {config.price_fight} 🧀 хавчика"))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.defoult_interface_with_key(
					f"Каждому вернулось по {config.price_fight} 🧀 хавчика"))

			if user1.changable_values.health_now > 0 and user2.changable_values.health_now <= 0:
				user2.changable_values.health_now = 0
				user1.user.number_win += 1
				user2.user.number_lose += 1
				user1.user.status = "wait"
				user2.user.status = "wait"
				user1.give_money(config.price_fight * 1.7)
				user1.save()
				user2.save()
				message += f"\n{user1.user.name} победил!!!"
				if self.fight.chat_id is not None:
					utils.edit_some_msg(vk_session, self.fight.chat_id,
									message,
									self.fight.message_id, True)
				self.delete_model()
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.end_fight(message))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.end_fight(message))
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.defoult_interface_with_key(
					f"{user1.user.name} выиграл {math.ceil(config.price_fight * 1.7 * 1.25) if user1.user.premium in ('prime', 'admin') else config.price_fight * 1.7} 🧀 хавчика"))

			if user1.changable_values.health_now <= 0 and user2.changable_values.health_now > 0:
				user1.changable_values.health_now = 0
				user2.user.number_win += 1
				user1.user.number_lose += 1
				user2.user.status = "wait"
				user1.user.status = "wait"
				user2.give_money(config.price_fight * 1.7)
				user2.save()
				user1.save()
				message += f"\n{user2.user.name} победил!!!"
				if self.fight.chat_id is not None:
					utils.edit_some_msg(vk_session, self.fight.chat_id,
									message,
									self.fight.message_id, True)
				self.delete_model()
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.end_fight(message))
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.end_fight(message))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.defoult_interface_with_key(
					f"{user2.user.name} выиграл {math.ceil(config.price_fight * 1.7 * 1.25) if user2.user.premium in ('prime', 'admin') else config.price_fight * 1.7} 🧀 хавчика"))

		if self.fight.status_fight == "friendly":
			damage1 = self.fight.damage_friendly1
			damage2 = self.fight.damage_friendly2
			message = f"{self.fight.number_round} раунд\n=====================\n"
			if self.fight.defend2 == "ноги":
				smile2 = "&#128094;"
			if self.fight.defend2 == "голову" or self.fight.defend2 == "голова":
				smile2 = "&#129301;"
			if self.fight.defend2 == "тело":
				smile2 = "&#128085;"
			if self.fight.defend2 == "ничего":
				smile2 = "&#128563;"
			if self.fight.attack1 != self.fight.defend2:
				if self.fight.attack1 == "ноги":
					smile1 = "&#128094;"
					self.fight.energy_friendly2 -= self.fight.damage_friendly1
				if self.fight.attack1 == "голову" or self.fight.attack1 == "голова":
					smile1 = "&#129301;"
					self.fight.health_friendly2 -= self.fight.damage_friendly1
				if self.fight.attack1 == "тело":
					smile1 = "&#128085;"
					if damage2 > 1:
						damage2 -= math.ceil(damage2 * config.coef_low_attack)
				message += f"{user1.user.name} ударил в {self.fight.attack1}{smile1} и попал, {user2.user.name} защищал {self.fight.defend2}{smile2}\n"
			else:
				message += f"{user2.user.name} защитил {self.fight.defend2}{smile2} от удара {user1.user.name}\n"
			if self.fight.defend1 == "ноги":
				smile1 = "&#128094;"
			if self.fight.defend1 == "голову" or self.fight.defend1 == "голова":
				smile1 = "&#129301;"
			if self.fight.defend1 == "тело":
				smile1 = "&#128085;"
			if self.fight.defend1 == "ничего":
				smile1 = "&#128563;"
			if self.fight.attack2 != self.fight.defend1:
				if self.fight.attack2 == "ноги":
					smile2 = "&#128094;"
					self.fight.energy_friendly1 -= self.fight.damage_friendly2
				if self.fight.attack2 == "голову" or self.fight.attack2 == "голова":
					smile2 = "&#129301;"
					self.fight.health_friendly1 -= self.fight.damage_friendly2
				if self.fight.attack2 == "тело":
					smile2 = "&#128085;"
					if damage1 > 1:
						damage1 -= math.ceil(damage1 * config.coef_low_attack)
				message += f"{user2.user.name} ударил в {self.fight.attack2}{smile2} и попал, {user1.user.name} защищал {self.fight.defend1}{smile1}\n"
			else:
				message += f"{user1.user.name} защитил {self.fight.defend1}{smile1} от удара {user2.user.name}\n"
			self.fight.damage_friendly1 = damage1
			self.fight.damage_friendly2 = damage2
			if self.fight.energy_friendly1 < 0:
				self.fight.energy_friendly1 = 0
			if self.fight.energy_friendly2 < 0:
				self.fight.energy_friendly2 = 0
			message += f'\nХарактеристики {user1.user.name}\n' \
					   f'&#128298; Урон: {self.fight.damage_friendly1} / {math.ceil(user1.user.damage * user1.changable_values.damage_multiplier)} \n ' \
					   f'&#10084; Здоровье: {self.fight.health_friendly1} / {math.ceil(user1.user.health_max * user1.changable_values.hp_multiplier)} \n' \
					   f'&#9889; Энергия: {self.fight.energy_friendly1} / {math.ceil(user1.user.energy_max * user1.changable_values.energy_multiplier)} \n' \
					   f'\nХарактеристики {user2.user.name}\n' \
					   f'&#128298; Урон: {self.fight.damage_friendly2} / {math.ceil(user2.user.damage * user2.changable_values.damage_multiplier)} \n' \
					   f'&#10084; Здоровье: {self.fight.health_friendly2} / {math.ceil(user2.user.health_max * user2.changable_values.hp_multiplier)} \n' \
					   f'&#9889; Энергия: {self.fight.energy_friendly2} / {math.ceil(user2.user.energy_max * user2.changable_values.energy_multiplier)} \n'

			if self.fight.health_friendly1 > 0 and self.fight.health_friendly2 > 0:
				self.fight.attack1 = None
				self.fight.attack2 = None
				self.fight.defend1 = None
				self.fight.defend2 = None
				self.fight.number_round += 1
				if self.fight.chat_id is not None:
					utils.edit_some_msg(vk_session, self.fight.chat_id,
										message,
										self.fight.message_id, True)
				self.save()
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.round_fight(message))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.round_fight(message))

			if self.fight.health_friendly1 <= 0 and self.fight.health_friendly2 <= 0:
				self.fight.health_friendly1 = 0
				self.fight.health_friendly2 = 0
				user1.save()
				user2.save()
				message += f"\nМежду {user1.user.name} и {user2.user.name} случилась ничья"
				if self.fight.chat_id is not None:
					utils.edit_some_msg(vk_session, self.fight.chat_id,
										message,
										self.fight.message_id, True)
				self.delete_model()
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.defoult_interface_with_key(message))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.defoult_interface_with_key(message))

			if self.fight.health_friendly1 > 0 and self.fight.health_friendly2 <= 0:
				user1.save()
				user2.save()
				message += f"\n{user1.user.name} победил!!!"
				if self.fight.chat_id is not None:
					utils.edit_some_msg(vk_session, self.fight.chat_id,
										message,
										self.fight.message_id, True)
				self.delete_model()
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.defoult_interface_with_key(message))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.defoult_interface_with_key(message))

			if self.fight.health_friendly1 <= 0 and self.fight.health_friendly2 > 0:
				user1.save()
				user2.save()

				message += f"\n{user2.user.name} победил!!!"
				if self.fight.chat_id is not None:
					utils.edit_some_msg(vk_session, self.fight.chat_id,
										message,
										self.fight.message_id, True)
				self.delete_model()
				utils.send_some_msg(vk_session, user1.user.vk_id, interface.defoult_interface_with_key(message))
				utils.send_some_msg(vk_session, user2.user.vk_id, interface.defoult_interface_with_key(message))

	def status_check_real_start(self, user):
		if user.user.status in ('name_setup'):
			raise Exception('крыса меняет имя')
		if user.user.status in ('fight'):
			raise Exception('крыса уже сражается')
		if user.user.status in ('registration'):
			raise Exception('крыса еще не зарегистрирована')
		user.not_dungeon_check()

	def status_check_friendly_start(self, user):
		if user.user.status in ('name_setup'):
			raise Exception('крыса меняет имя')
		if user.user.status in ('fight'):
			raise Exception('крыса уже сражается')
		if user.user.status in ('registration'):
			raise Exception('крыса еще не зарегистрирована')
		user.not_dungeon_check()

	def delete_model(self):
		self.fight.delete_instance()
