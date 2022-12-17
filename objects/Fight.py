from model.Fight_model import Fight_model


class Fight():

	def __init__(self, user_id, situation):
		self.fight = self.get_fight_by_user_id(user_id)
		if situation == "start":
			self.fight




	def get_fight_by_user_id(self, user_id):
		try:
			return Fight_model().get(vk_id1=user_id)
		except:
			try:
				return Fight_model().get(vk_id2=user_id)
			except:
				Fight_model.create(
					vk_id1 = user_id,
					number_round = 1,
					agree1 = False,
					agree2 = False
				)
				return Fight_model().get(vk_id1=user_id)

	def save(self):
		self.fight.save()


	def start(self):
		try:
			self.user.take_money(self.bj.bet)
		except Exception as e:
			return "У вас нет столько хавчика"


	def status_check_start(self,user):
		if user.user.status in ('name_setup'):
			raise Exception('Крыса меняет имя')
		if user.user.status in ('work'):
			raise Exception('Крыса на работе')
		if user.user.status in ('fight'):
			raise Exception('Крыса уже сражается')