from model.Bag import Bag
from model.Character import Character
from model.Checks import Checks
from objects.User import User
from random import choice
from foto import config_foto

def main():

		# i=0
		# users = Character().select()
		# for user in users:
		# 	try:
		# 		i+=1
		# #		print (user)
		# 		u = User(user.vk_id)
		# 		u.reset_points()
		# 		u.reset_evolve()
		# # 			Bag().create(
		# # 				vk_id=user.vk_id,
		# # 				kit =0,
		# # 				energetik =0,
		# # 				money =0
		# # 			)pri
		# 	except:
				# print(user.vk_id)
			user = User(221597320)
		

			user.appearance.body = f"{choice(config_foto.list_body)}"
			user.appearance.ears = f"{choice(config_foto.list_ears)}"
			user.appearance.mouth = f"{choice(config_foto.list_mouth)}"
			user.appearance.musket = f"{choice(config_foto.list_musket)}"
			user.appearance.tale = f"{choice(config_foto.list_tale)}"
			user.appearance.eyes = f"{choice(config_foto.list_eyes)}"
			user.appearance.save()
			print(user.appearance.body)


main()
print("done")