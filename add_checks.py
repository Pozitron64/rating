from model.Bag import Bag
from model.Character import Character
from model.Checks import Checks
from objects.User import User

def main():
	users = Character().select()
	for user in users:
		print (user)
		u = User(user.vk_id)
		u.reset_points()
		u.reset_evolve()
		
		# Bag().create(
		# 	vk_id=user.vk_id,
		# 	kit =0,
		# 	energetik =0,
		# 	money =0
		# )


main()