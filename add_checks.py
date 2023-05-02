from model.Bag import Bag
from model.Character import Character
from model.Work_model import Work_model
from model.Checks import Checks
from objects.User import User
from random import choice
from foto import config_foto
from datetime import datetime,timedelta

def main():

		i=0
		works = Work_model().select()
		for work in works:
			try:
				user = User(user_id = 	work.vk_id)
				user.user.money += 200
				work.date_start = datetime.today() - timedelta(days=1)
				user.save()
				work.save()
				print(work)
			except Exception as e:
				print('[]')
			# user = User(221597320)
		# print(datetime.today() - timedelta(days=1))

			# user.appearance.body = f"{choice(config_foto.list_body)}"
			# user.appearance.ears = f"{choice(config_foto.list_ears)}"
			# user.appearance.mouth = f"{choice(config_foto.list_mouth)}"
			# user.appearance.musket = f"{choice(config_foto.list_musket)}"
			# user.appearance.tale = f"{choice(config_foto.list_tale)}"
			# user.appearance.eyes = f"{choice(config_foto.list_eyes)}"
			# user.appearance.save()
			# print(user.appearance.body)


main()
print("done")