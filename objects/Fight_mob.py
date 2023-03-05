import interface
import utils
from model.Fight_mob_model import Fight_mob_model


class Fight_mob():

	def __init__(self, user):
		try:
			self.fight_mob = self.get_fight_by_user_id(user.user.vk_id)
		except:
			self.fight_mob = None

	def get_fight_by_user_id(self, user_id):
		return Fight_mob_model().get(vk_id=user_id)

	def start(self, user, name, vk_session):
		if self.fight_mob is None:
			self.status_check_mob_start(user)
			if self.fight is None:
				user.user.status = "fight"
				user.save()
				Fight_mob_model().create(
					vk_id=user.user.vk_id,
					number_round=1,
				)
				utils.send_some_msg(vk_session, user.user.vk_id, interface.waiting_fight(user))


	def status_check_mob_start(self, user):
		if user.user.status in ('name_setup'):
			raise Exception('крыса меняет имя')
		if user.user.status in ('work'):
			raise Exception('крыса работает')
		if user.user.status in ('fight'):
			raise Exception('крыса уже сражается')
		if user.user.status in ('registration'):
			raise Exception('крыса еще не зарегистрирована')