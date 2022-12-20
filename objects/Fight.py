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
					Fight_model().create(
						vk_id1=user.user.vk_id,
						vk_id2=user2.user.vk_id,
						number_round=1,
						status_fight=status_fight,
						agree1=True,
						agree2=False
					)
					utils.send_some_msg(vk_session, user.user.vk_id,
										interface.waiting_fight(user))
					utils.send_some_msg(vk_session, user2.user.vk_id,
										interface.check_fight(user))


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

	def status_check_start(self, user):
		if user.user.status in ('name_setup'):
			raise Exception('Крыса меняет имя')
		if user.user.status in ('work'):
			raise Exception('Крыса на работе')
		if user.user.status in ('fight'):
			raise Exception('Крыса уже сражается')
