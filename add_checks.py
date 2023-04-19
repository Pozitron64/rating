from model.Bag import Bag
from model.Character import Character
from model.Checks import Checks
from objects.User import User

def main():

		i=0
		users = Character().select()
		for user in users:
			try:
				i+=1
		#		print (user)
				u = User(user.vk_id)
				u.reset_points()
				u.reset_evolve()
		# 			Bag().create(
		# 				vk_id=user.vk_id,
		# 				kit =0,
		# 				energetik =0,
		# 				money =0
		# 			)pri
			except:
				print(user.vk_id)

	


main()
print("done")